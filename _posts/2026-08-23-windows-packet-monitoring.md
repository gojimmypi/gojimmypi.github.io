---
layout: post
title: "Windows Packet Monitoring and Connection Auditing"
date: '2026-08-23'
author: gojimmypi
description: "Investigating unexpected web server requests using Windows PowerShell, Wireshark, and Windows Filtering Platform connection auditing."
tags:
- Doom
- ULX3S
- FPGA
- Radiona
- Eventlog
- Firewall
- Wireshark
- Audit
- Windows
- PowerShell
- Networking
- WIP
---



While developing the ULX3S [Hazard3-Doom web interface](https://gojimmypi.github.io/Hazard3-Doom/) 
(see [source](https://github.com/gojimmypi/Hazard3-Doom/tree/develop/web)), 
I needed to determine the source of odd requests:

```text
gojimmypi:/mnt/c/workspace/Hazard3-Doom/web
$ python3 -m http.server 8000
Serving HTTP on 0.0.0.0 port 8000 (http://0.0.0.0:8000/) ...
192.168.142.25 - - [24/Aug/2026 05:40:08] "GET / HTTP/1.1" 200 -
192.168.142.25 - - [24/Aug/2026 05:40:17] code 501, message Unsupported method ('POST')
192.168.142.25 - - [24/Aug/2026 05:40:17] "POST /mcp HTTP/1.1" 501 -
192.168.142.25 - - [24/Aug/2026 05:40:17] "GET / HTTP/1.1" 200 -
192.168.142.25 - - [24/Aug/2026 05:40:17] code 404, message File not found
192.168.142.25 - - [24/Aug/2026 05:40:17] "GET /loginMsg.js HTTP/1.1" 404 -
192.168.142.25 - - [24/Aug/2026 05:40:17] code 404, message File not found
192.168.142.25 - - [24/Aug/2026 05:40:17] "GET /cgi/get.cgi?cmd=home_login HTTP/1.1" 404 -
```

Who's listening:

```ps1
while ($true) {
    Get-NetTCPConnection -RemotePort 8000 -ErrorAction SilentlyContinue |
        Select-Object LocalAddress,LocalPort,RemoteAddress,RemotePort,State,OwningProcess |
        ForEach-Object {
            $p = Get-Process -Id $_.OwningProcess -ErrorAction SilentlyContinue
            [PSCustomObject]@{
                Time          = Get-Date
                Process       = $p.ProcessName
                PID           = $_.OwningProcess
                LocalAddress  = $_.LocalAddress
                LocalPort     = $_.LocalPort
                RemoteAddress = $_.RemoteAddress
                RemotePort    = $_.RemotePort
                State         = $_.State
            }
        }
    Start-Sleep -Milliseconds 100
}
```

Where's the IP:

```ps1
Get-NetIPAddress -IPAddress 192.168.142.25 |
    Format-List *
```

Filter in Wireshark:

```text
tcp.port == 8000
```

Inject known test:

```ps1
Invoke-WebRequest http://192.168.142.25:8000/
```

Enable auditing:

```powershell
auditpol /set /subcategory:"Filtering Platform Connection" /success:enable
```

Query audit:

```powershell
Get-WinEvent -FilterHashtable @{
    LogName = 'Security'
    Id      = 5156
} -MaxEvents 500 |
Where-Object {
    $_.Message -match '8000'
} |
Select-Object TimeCreated, Message
```

Query audit during time period:

```powershell
$start = [datetime]'2026-08-24 05:39:50'
$end   = [datetime]'2026-08-24 05:40:40'

Get-WinEvent -FilterHashtable @{
    LogName   = 'Security'
    Id        = 5156
    StartTime = $start
    EndTime   = $end
} |
Where-Object {
    $_.Message -match '8000'
} |
Select-Object TimeCreated, Message |
Format-List
```

Disable audit:

```powershell
auditpol /set /subcategory:"Filtering Platform Connection" /success:disable
```

Get audit status:

```powershell
auditpol /get /subcategory:"Filtering Platform Connection"
```


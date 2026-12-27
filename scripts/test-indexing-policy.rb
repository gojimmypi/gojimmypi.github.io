# Exercise the shared Liquid policy independently of GitHub API access.
require "liquid"

template = Liquid::Template.parse(File.read(File.join(__dir__, "../_includes/indexing_policy.html")))
production = {
  "github" => {"repository_nwo" => "gojimmypi/gojimmypi.github.io"},
  "url" => "https://gojimmypi.github.io",
  "baseurl" => "",
  "preview_site" => false
}

cases = [
  ["production", production, "production", "allow"],
  ["staging", production.merge("github" => {"repository_nwo" => "gojimmypi-test/gojimmypi-test.github.io"}), "production", "deny"],
  ["unknown", production.merge("github" => {"repository_nwo" => "gojimmypi/other"}), "production", "deny"],
  ["missing metadata", production.reject { |key, _| key == "github" }, "production", "deny"],
  ["development", production, "development", "deny"],
  ["preview", production.merge("preview_site" => true), "production", "deny"],
  ["alternate hostname", production.merge("url" => "https://gojimmypi-test.github.io"), "production", "deny"],
  ["alternate baseurl", production.merge("baseurl" => "/gridster-jekyll-theme"), "production", "deny"]
]

cases.each do |name, site, environment, expected|
  actual = template.render!("site" => site, "jekyll" => {"environment" => environment}).strip
  abort "FAIL: #{name}: expected #{expected}, got #{actual.inspect}" unless actual == expected
  puts "PASS: #{name}"
end

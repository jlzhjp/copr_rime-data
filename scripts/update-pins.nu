#!/usr/bin/env nu

# Refresh upstream commits in the spec and bump its snapshot version.

def replace-block [text: string, start: string, end: string, body: string] {
    let before = $text | split row $start | first
    let after = $text | split row $end | last
    [$before $start (char newline) $body (char newline) $end $after] | str join
}

let repo = $env.FILE_PWD | path dirname
let spec = $repo | path join rime-data.spec
let fetch_pins = $env.FILE_PWD | path join fetch-pins.nu
let schemas_file = $repo | path join schemas.txt

let original = open --raw $spec
let schemas = open --raw $schemas_file
    | lines
    | where {|line| ($line | str trim) != "" and not ($line | str starts-with "#") }
let pins = ^nu $fetch_pins | from nuon
let source_macros = 1..($schemas | length)
    | each {|number| $"%{SOURCE($number)}" }
    | str join " "

let pin_lines = $pins | each {|pin|
    let macro = $pin.name | str replace --all "-" "_"
    $"%global ($macro)_commit ($pin.commit)"
} | append $"%global schema_sources ($source_macros)" | str join (char newline)

let source_lines = $schemas | enumerate | each {|schema|
    let number = $schema.index + 1
    let name = $schema.item
    let macro = $name | str replace --all "-" "_"
    let commit = $"%{($macro)_commit}"
    let label = $"Source($number):" | fill --alignment left --width 16
    $"($label)https://github.com/rime/rime-($name)/archive/($commit)/rime-($name)-($commit).tar.gz#/($name).tar.gz"
} | str join (char newline)

let refreshed = replace-block $original "# BEGIN generated pins" "# END generated pins" $pin_lines
let refreshed = replace-block $refreshed "# BEGIN generated schema sources" "# END generated schema sources" $source_lines

if $refreshed == $original {
    print "All pins are up to date."
    exit 0
}

let today = date now | format date "%Y%m%d"
let pin_date = date now | format date "%Y-%m-%d"
let refreshed = $refreshed
    | str replace --regex '(?m)^Version:\s+.*$' $"Version:        1.0.($today)"
    | str replace --regex '(?m)^# All upstream repos are pinned to their default-branch HEAD as of .*\.$' $"# All upstream repos are pinned to their default-branch HEAD as of ($pin_date)."

($refreshed | str trim --right) + (char newline) | save --force $spec
^git -C $repo diff -- $spec

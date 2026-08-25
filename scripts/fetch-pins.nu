#!/usr/bin/env nu

# Print the current default-branch commit of plum and every configured schema.

let schemas = open --raw ($env.FILE_PWD | path dirname | path join schemas.txt)
    | lines
    | where {|line| ($line | str trim) != "" and not ($line | str starts-with "#") }

let repositories = [{ name: plum, repository: rime/plum }]
    | append ($schemas | each {|name|
        { name: $name, repository: $"rime/rime-($name)" }
    })

$repositories
| each {|package|
    let result = do {
        ^git ls-remote $"https://github.com/($package.repository).git" HEAD
    } | complete

    if $result.exit_code != 0 {
        error make { msg: ($result.stderr | str trim) }
    }

    let commit = $result.stdout | split row (char tab) | first

    { name: $package.name, commit: $commit }
}
| to nuon

#!/bin/zsh

echo "all filenames that occur more than once"
find . -type f | awk -F/ '{print $NF}' | sort | uniq -d
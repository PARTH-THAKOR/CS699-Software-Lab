#!/bin/zsh

echo "10 largest directories inside home directory"
du -sh ~/* 2>/dev/null | sort -hr
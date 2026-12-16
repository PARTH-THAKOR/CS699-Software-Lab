#!/bin/bash

dir="$1"

if [ -d "$dir" ]; then
    echo "directory $dir exits"

else 
    echo "directory $dir not exits"

fi

echo "total no of files in $dir"
cd $dir && ls -l | wc -l

echo "total disk usage by $dir directory"
du -sh "$dir"

echo "files in sorted order"
ls -lt $dir

echo "analysis completed"
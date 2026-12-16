#!/bin/zsh

for directory in "$@"
do 
    if [ -d "$directory" ]
    then
        echo "$directory exists"

        echo "total number of files in $directory"
        find "$directory" -type f | wc -l

        disk_usage_size=$(du -sk "$directory" | cut -f1)

        echo "total disk usage of $directory is $disk_usage_size KB"

        if [ "$disk_usage_size" -lt 100000 ]
        then 
            echo "$directory is small"
        
        elif [ "$disk_usage_size" -ge 100000 -a  "$disk_usage_size" -le 1000000 ]
        then 
            echo "$directory is medium"
        else
            echo "$directory is large"
        fi
    
    else 
        echo "$directory not exists"
    fi
done

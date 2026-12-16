#!/bin/zsh

echo "User Login Report" > user_info.txt
echo "All users currently logged in: $(who | awk '{print $1}')" >> user_info.txt
echo "Login time of each user: $(who | awk '{print $1, $3, $4}')" >> user_info.txt
echo "Number of logged-in users: $(who | wc -l)" >> user_info.txt
if who | awk '{print $1}' | grep -q "$1"
then 
    echo "user $1 logged in" >> user_info.txt
else 
    echo "user $1 not logged in" >> user_info.txt
fi
echo "The last 10 user logins: $(last| head -n10)" >> user_info.txt
echo "Number of unique users who logged in: $(who | awk '{print $1}' | sort | uniq | wc -l)" >> user_info.txt
echo "The most recent logins: $(last | head -n1)" >> user_info.txt

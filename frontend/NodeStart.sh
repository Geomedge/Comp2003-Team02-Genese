#!/bin/bash
# Script To Start Node Server Locally!

PS3="Enter Your Choice: "
options=("Build" "Run")

select choice in "${options[@]}"; do
    case $choice in
        "Build")
            npm run build
            break
            ;;
        "Run")
            npm run dev
            break
            ;;
        *)
            echo "Invalid option. Please choose 1 or 2."
            ;;
    esac
done
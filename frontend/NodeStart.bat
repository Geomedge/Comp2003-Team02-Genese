@echo off
:menu
echo This is for starting a node server locally!
echo 1) Build
echo 2) Run
choice /c 12 /n /m "Enter Your Choice: "

if errorlevel 2 (
    call npm run dev
    goto :eof
)
if errorlevel 1 (
    call npm run build
    goto :eof
)
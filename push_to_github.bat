@echo off
echo ========================================
echo   PUSH TO GITHUB
echo ========================================
echo.
echo Repository: https://github.com/Arnav1611/lung-cancer-detection-cnn
echo.
echo IMPORTANT: You need a Personal Access Token
echo Get it from: https://github.com/settings/tokens
echo.
echo ========================================
echo.
pause
echo.
echo Pushing to GitHub...
echo.
git push -u origin main
echo.
echo ========================================
echo.
if %ERRORLEVEL% EQU 0 (
    echo SUCCESS! Your project is now on GitHub!
    echo Visit: https://github.com/Arnav1611/lung-cancer-detection-cnn
) else (
    echo FAILED! Check the error message above.
    echo.
    echo Common issues:
    echo 1. Repository not created on GitHub yet
    echo 2. Wrong credentials (use Personal Access Token)
    echo 3. Network issues
)
echo.
echo ========================================
pause

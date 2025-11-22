@echo off
REM Simple Windows batch script to test the backend
REM Make sure the backend is running first!

echo Testing backend health check...
curl http://localhost:8080/health
echo.
echo.

echo Testing analyze endpoint...
curl -X POST http://localhost:8080/analyze -H "Content-Type: application/json" -d "{\"sentence\": \"仕事を始めます\"}"
echo.

pause


@echo off
echo Running Git commands to ignore changes to specific files...
git update-index --assume-unchanged config_variables.yml
for %%f in (reports\*.html) do git update-index --assume-unchanged %%f
echo Done! Changes to config_variables.yml and report files will no longer be tracked.
echo.
echo Note: If you add new report files, you may need to run this script again.
echo To start tracking changes again, use:
echo git update-index --no-assume-unchanged config_variables.yml
echo git update-index --no-assume-unchanged reports\*.html
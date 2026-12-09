# NOTES
- Three unit tests were broken. Debugged and identified them by pure manual code analysis/ debugging
- Fixed the unit test cases by making fixes in function defintions as required and re-tested by re-running the tests.
- For adding new search API - gave the Claude (I dont have claude code / premium) just a basic prompt

```
add search(jobs, city=None, role_contains=None, fresher_only=True) to jobfeed/feed.py and serve it as GET /jobs?city=Pune&q=analyst (any framework).
```

- Also added a prompt to write test cases for newly added API
- For front end development - asked claude with following prompt 

```
build one mobile-first page that shows the fresher feed with a city filter and a search box, and deploy it
```
- It gave me nice HTML page with required UI. With custome hardcoded output

- Next I tested it myself and realized I need to load response from `load` API and not one given by claude. So I updated python code to read from `load` API

- Lastly tested the webpage myself by deploying webpage and APIs on local server.

- As I am fairly new to Python , took assistance from Claude to know steps to do deployment.
# 1.Create a list include all datatypes and update value in dictionary.
from itertools import count

lis =[10,20.2,True,0j,"pooja",["venky","g"],(200,50),{"lokesh":200},{"hello"}]
for i in lis:
    if type(i) ==dict:
        i["lokesh"]=500
print(lis)

# 2.Input=[12,126,"236",12,"world"]    Output=[12,12],explain it
l=[12,126,"236",12,"world"]
l1 =[]
for i in l:
    if l.count(i)>1:
        l1.append(i)
print(l1)

# 3.What is fixture where you have used it?
'''
Fixture is a inbuilt functing in pytest which is used as a decorator,
for the normal functing those which are commonly used in my project for 
eg: i have used fixture for setup and tardown of the browser and 
also i have used it for automatic report generation 
by using @pytest.fixture(scope =session) 
'''

# 4.explain inheritance and type of inheritance with examples

# 5.explain decorator and give some real time examples
# 6.can u explain me about your company
# 7.difference between append and extend with examples
# 8.difference between immutable and mutable datatypes
# 9.how to handle dropdown write a script and explain
from selenium.webdriver.support.select import Select

# 10.what are the challenges you have faced and how you resolved it
# 11.what are the different types of framework
# 12.explain structure of framework
# 13.explain api testing
# 14.what is git and github what is the workflow
# 15.how many scripts you wrote
# 16.which oops concepts you have used in your framework and explain it with example
# 17.while running a scripts what are the problems you have faced
# 18.explain about assert
# 19.what is method overriding and method overloading explain with examples
# 20.what type of tests you have done in manual like regression,smoke,sanity testing
# 21.how you handled failures
# 22.explain me about data driven how you fetched the data
# 23.which tool you have used to write test cases
# 24.did u followed agile in your project
'''Yes, we followed the Agile Scrum methodology in our project.
Our development and testing activities were organized into 2-week sprints.
Each sprint began with a Sprint Planning meeting,
where we received the user stories and discussed acceptance criteria.'''
# 25.explain me your daily routine
'''Then, I attend the daily stand-up meeting with the team to update my progress, discuss blockers, 
and align with developers and the Scrum Master.

After that, I usually:
• Review new user stories and update test scenarios in Jira/TestRail.
• Write or update test cases for upcoming features.
• Work on automation scripts (mainly using Pytest + Selenium) for regression and smoke testing.
• Execute manual testing if there are new functionalities or UI changes.
• Log any defects in Jira with proper screenshots and logs.
• Re-run failed automation tests and perform debugging.
• At the end of the day, 
I update the QA dashboard/test summary report and communicate test status to the team.'''
# 26.explain about jenkins
# 27.explain how to create branch
# 28.explain merge conflict concept in github
# 29.assume that your script is correct and when u run it, scripts get failed what may be the reason.
# 30.what is the flow of framework
# 31.what are the modules you have used in python
# 32.which tool you have used to write api automation scripts
s ='i am python'
s1 =
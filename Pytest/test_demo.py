
import pytest

#  Any pytest file should start with test_ or end with _test

# pytest method names should start with test

# any code should be wrapped in method only

def test_firstProgram():
    print("Hello")

@pytest.mark.xfail
def test_greet():
    print("Good Morning")    

def test_crossbrowser(crossbrowser):
    return crossbrowser[1]    
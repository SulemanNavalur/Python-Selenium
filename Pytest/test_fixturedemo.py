 
import pytest


# @pytest.fixture() 
# def setup():
#     print("i will be executing first")
#     yield
#     print("i will be executed last")

@pytest.mark.usefixtures("setup")
class TestExample:

    def test_fixturedemo(self):
        print("i will execute steps in fixturedemo method")   

    def test_fixturedemo1(self):
        print("i will execute steps in fixturedemo1 method")   

    def test_fixturedemo2(self):
        print("i will execute steps in fixturedemo2 method")   

    def test_fixturedemo3(self):
        print("i will execute steps in fixturedemo3 method")   
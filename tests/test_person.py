import os
import sys
# When running this file directly, ensure project root is on sys.path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from person import Person

def test_can_create_person_1():
    person_1 = Person("John", 17, "Canada")
    print(str(person_1))
    assert person_1.name == "John"
    assert person_1.age == 17
    assert person_1.country == "Canada"

def test_can_create_person_2():
    person_2 = Person("Maria", 25, "Spain")
    print(str(person_2))
    assert person_2.name == "Maria"
    assert person_2.age == 25
    assert person_2.country == "Spain"

def test_person_1_string():
    person_1 = Person("John", 17, "Canada")
    assert str(person_1) == "John is 17 years old and is from Canada."
    print(str(person_1))

def test_person_2_string():
    person_2 = Person("Maria", 25, "Spain")
    assert str(person_2) == "Maria is 25 years old and is from Spain."
    print(str(person_2))

def test_person_1_cannot_vote():
    person_1 = Person("John", 17, "Canada")
    print(person_1.can_vote())
    assert person_1.can_vote() == False

def test_person_2_can_vote():
    person_2 = Person("Maria", 25, "Spain")
    print(person_2.can_vote())
    assert person_2.can_vote() == True

test_can_create_person_1()
test_can_create_person_2()
test_person_1_string()
test_person_2_string()
test_person_1_cannot_vote()
test_person_2_can_vote()
# Example usage

Justin = Person("Justin", 20, "USA")
print(Justin)
print(Justin.can_vote())  # True

Kyle = Person("Kyle", 16, "UK")
print(Kyle)
print(Kyle.can_vote())    # False
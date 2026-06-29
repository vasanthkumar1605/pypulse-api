import sys
sys.dont_write_bytecode = True
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="PyPulse Core Learning API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
)

# Your expanded progressive roadmap database
database_curriculum = {
    1: {
        "day": 1,
        "level": "Beginner",
        "title": "Variables & Core Data Types",
        "concept": "Variables are containers for storing data values. Python dynamically infers types like integers, floats, strings, and booleans without explicit declarations.",
        "challenge": "Assign a profile's name, age, and skill level to variables and print them using an f-string.",
        "code": "name = \"Dev\"\nage = 21\nis_ready = True\nprint(f\"User {name} ({age}) is ready: {is_ready}\")"
    },
    2: {
        "day": 2,
        "level": "Beginner",
        "title": "Conditional Statements (if/else)",
        "concept": "Conditionals control the flow of execution based on boolean truth values using clean indentation rules.",
        "challenge": "Write a snippet that checks a user's grade score and prints 'Pass' if it is 50 or above, otherwise 'Fail'.",
        "code": "score = 78\nif score >= 50:\n    print(\"Pass\")\nelse:\n    print(\"Fail\")"
    },
    3: {
        "day": 3,
        "level": "Intermediate",
        "title": "Loops: Finding Factorials",
        "concept": "Loops execute a block of code repeatedly. A factorial ($n!$) multiplies a number by every integer below it down to 1.",
        "challenge": "Use a standard standard 'while' loop or a 'for' loop to calculate the factorial of 5 ($5 \\times 4 \\times 3 \\times 2 \\times 1$).",
        "code": "num = 5\nfactorial = 1\nfor i in range(1, num + 1):\n    factorial *= i\nprint(f\"Factorial of {num} is {factorial}\")"
    },
    4: {
        "day": 4,
        "level": "Intermediate",
        "title": "Prime Number Checker",
        "concept": "A prime number is greater than 1 and only divisible by 1 and itself. We use the modulo operator (%) inside a loop to test divisibility rules.",
        "challenge": "Write a script that loops up to the square root of a number to determine if it is a prime number.",
        "code": "num = 11\nis_prime = True\nfor i in range(2, int(num**0.5) + 1):\n    if num % i == 0:\n        is_prime = False\n        break\nprint(f\"Is {num} prime? {is_prime}\")"
    },
    5: {
        "day": 5,
        "level": "Pro",
        "title": "Fibonacci Sequence",
        "concept": "The Fibonacci sequence is a series where each number is the sum of the two preceding ones ($0, 1, 1, 2, 3, 5, 8...$).",
        "challenge": "Generate the first 10 numbers of the Fibonacci sequence using a loop.",
        "code": "n = 10\na, b = 0, 1\nfor _ in range(n):\n    print(a, end=' ')\n    a, b = b, a + b"
    }
}

@app.get("/api/v1/challenges/all")
def get_all_challenges():
    """Returns the entire interactive curriculum outline."""
    return database_curriculum

@app.get("/api/v1/challenges/{day_id}")
def get_single_challenge(day_id: int):
    """Returns a single specific challenge when clicked."""
    return database_curriculum.get(day_id, database_curriculum[1])
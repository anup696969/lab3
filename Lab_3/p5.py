def student_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key.capitalize()}: {value}")

student_profile(name="Ram", age=17, grade="11th")

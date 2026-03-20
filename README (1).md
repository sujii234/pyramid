# ⭐ Pyramid Pattern Generator

This is a simple Python program that prints a pyramid pattern using `*`
(asterisks). The height of the pyramid is defined by the user.

------------------------------------------------------------------------

## 📌 Features

-   Takes user input for number of rows\
-   Generates a centered pyramid pattern\
-   Uses basic loops and string manipulation\
-   Beginner-friendly Python code

------------------------------------------------------------------------

## 🧾 Code Explanation

The script works by: 1. Taking input from the user for the number of
rows\
2. Using a `for` loop to iterate through each row\
3. Printing spaces to align the pyramid\
4. Printing stars (`*`) in increasing odd numbers

------------------------------------------------------------------------

## 🧑‍💻 Source Code

``` python
rows = int(input("Enter number of rows: "))
for i in range(1, rows + 1):
    # spaces
    print(" " * (rows - i), end="")

    # stars
    print("*" * (2 * i - 1))
```

------------------------------------------------------------------------

## ▶️ How to Run

1.  Make sure Python is installed on your system\
2.  Save the file as `pyramid.py`\
3.  Open terminal or command prompt\
4.  Run the script:

``` bash
python pyramid.py
```

5.  Enter the number of rows when prompted

------------------------------------------------------------------------

## 📷 Example Output

    Enter number of rows: 5
        *
       ***
      *****
     *******
    *********

------------------------------------------------------------------------

## 🎯 Use Cases

-   Learning Python loops\
-   Practicing pattern printing\
-   Beginner programming exercises

------------------------------------------------------------------------

## 📚 Requirements

-   Python 3.x

------------------------------------------------------------------------

## 🤝 Contributing

Feel free to improve this project by: - Adding more patterns\
- Optimizing the code\
- Creating a GUI version

------------------------------------------------------------------------

## 📄 License

This project is open-source and free to use.

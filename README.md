# Ex.No:06 JavaScript Calculator
## Date:
## AIM

To design and develop a simple calculator using HTML, CSS, and JavaScript to perform basic arithmetic operations such as addition, subtraction, multiplication, and division.

## ALGORITHM

1. Create an HTML page to design the calculator interface.
2. Create a display field to show the numbers and calculation results.
3. Create buttons for digits from 0 to 9 and arithmetic operators.
4. Use CSS to arrange and style the calculator buttons and display.
5. Write JavaScript functions to handle button clicks.
6. Store the entered numbers and operators in the calculator display.
7. Use JavaScript to evaluate the arithmetic expression.
8. Display the calculated result on the calculator screen.
9. Provide a clear button to reset the calculator.
10. Test the calculator with different arithmetic operations.

## PROGRAM
```

<html>
<head>
    <title>Calculator</title>
    <style>
        .calc { width: 200px; margin: 50px auto; text-align: center; }
        input { width: 180px; height: 30px; margin-bottom: 10px; text-align: right; }
        button { width: 42px; height: 42px; margin: 2px; }
    </style>
</head>
<body>
    <div class="calc">
        <input type="text" id="display" readonly><br>
        <button onclick="add('7')">7</button>
        <button onclick="add('8')">8</button>
        <button onclick="add('9')">9</button>
        <button onclick="add('/')">/</button><br>
        <button onclick="add('4')">4</button>
        <button onclick="add('5')">5</button>
        <button onclick="add('6')">6</button>
        <button onclick="add('*')">*</button><br>
        <button onclick="add('1')">1</button>
        <button onclick="add('2')">2</button>
        <button onclick="add('3')">3</button>
        <button onclick="add('-')">-</button><br>
        <button onclick="add('0')">0</button>
        <button onclick="clr()">C</button>
        <button onclick="calc()">=</button>
        <button onclick="add('+')">+</button>
    </div>

    <script>
        let d = document.getElementById('display');
        function add(v) { d.value += v; }
        function clr() { d.value = ''; }
        function calc() { d.value = eval(d.value); }
    </script>
</body>
</html>

```


## OUTPUT
<img width="1858" height="813" alt="image" src="https://github.com/user-attachments/assets/31c073c9-39c8-4962-9a4a-4c46aaf30b64" />



## RESULT

Thus, a JavaScript-based calculator was successfully designed and developed to perform basic arithmetic operations using HTML, CSS, and JavaScript.



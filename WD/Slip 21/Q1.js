// Slip 21 check.js
// Q. 1) Add a JavaScript File in Codeigniter. The Javascript code should check whether a number is
// positive or negative. [Marks 15]

function checkNumber()
{
    var n = document.getElementById("no").value;

    if(n > 0)
    {
        document.getElementById("msg").innerHTML = "Number is Positive";
    }
    else if(n < 0)
    {
        document.getElementById("msg").innerHTML = "Number is Negative";
    }
    else
    {
        document.getElementById("msg").innerHTML = "Number is Zero";
    }
}


/* index.php --(Seperate file) Slip 21

<?php
?>
<html>
<head>
<script src="check.js"></script>
</head>
<body>
Enter Number : <input type="text" id="no"><br><br>
<input type="button" value="Check" onclick="checkNumber()">
<p id="msg"></p>
</body>
</html>


*/

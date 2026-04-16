<?php
// Slip 29
// Q. 1) Write a PHP script for the following: Design a form to accept a number from the user.
// Perform the operations and show the results.
// 1) Fibonacci Series.
// 2) To find sum of the digits of that number.
// (Use the concept of self processing page.) [Marks 15]

if(isset($_POST['submit']))
{
    $n = $_POST['no'];

    echo "Fibonacci Series : ";
    $a = 0;
    $b = 1;
    echo $a." ".$b." ";

    for($i=3; $i<=$n; $i++)
    {
        $c = $a + $b;
        echo $c." ";
        $a = $b;
        $b = $c;
    }

    $sum = 0;
    $temp = $n;
    while($temp > 0)
    {
        $r = $temp % 10;
        $sum = $sum + $r;
        $temp = (int)($temp / 10);
    }

    echo "<br><br>Sum of digits = ".$sum;
}
?>
<html>
<body>
<form method="post" action="">
Enter Number : <input type="text" name="no"><br><br>
<input type="submit" name="submit" value="Submit">
</form>
</body>
</html>

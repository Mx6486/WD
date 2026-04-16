<?php
// Slip 4
// Q. 1) Write a PHP script to accept Employee details (Eno, Ename, Address) on first page. On second
// page accept earning (Basic, DA, HRA). On third page print Employee information (Eno, Ename, Address,
// Basic, DA, HRA, Total) [ Use Session] [Marks 15]

session_start();

if(isset($_POST['submit']))
{
    $_SESSION['eno']=$_POST['eno'];
    $_SESSION['ename']=$_POST['ename'];
    $_SESSION['addr']=$_POST['addr'];
    header("location:page2.php");
}
?>
<html>
<body>
<form method="post">
Employee No : <input type="text" name="eno"><br><br>
Employee Name : <input type="text" name="ename"><br><br>
Address : <input type="text" name="addr"><br><br>
<input type="submit" name="submit" value="Next">
</form>
</body>
</html>



<!-- 

page2.php

<?php
session_start();
if(isset($_POST['submit']))
{
    $_SESSION['basic']=$_POST['basic'];
    $_SESSION['da']=$_POST['da'];
    $_SESSION['hra']=$_POST['hra'];
    header("location:page3.php");
}
?>
<html>
<body>
<form method="post">
Basic : <input type="text" name="basic"><br><br>
DA : <input type="text" name="da"><br><br>
HRA : <input type="text" name="hra"><br><br>
<input type="submit" name="submit" value="Show">
</form>
</body>
</html>


page3.php

<?php
session_start();

$total=$_SESSION['basic']+$_SESSION['da']+$_SESSION['hra'];
?>
<html>
<body>
<?php
echo "Employee No = ".$_SESSION['eno']."<br>";
echo "Employee Name = ".$_SESSION['ename']."<br>";
echo "Address = ".$_SESSION['addr']."<br>";
echo "Basic = ".$_SESSION['basic']."<br>";
echo "DA = ".$_SESSION['da']."<br>";
echo "HRA = ".$_SESSION['hra']."<br>";
echo "Total = ".$total;
?>
</body>
</html>

-->

<?php
// Slip 3
// Q. 1) Write a PHP script to accept username and password. If in the first three chances, username and
// password entered is correct then display second form with “Welcome message” otherwise display error
// message. [Use Session] [Marks 15]

session_start();

if(!isset($_SESSION['cnt']))
{
    $_SESSION['cnt']=0;
}

if(isset($_POST['submit']))
{
    $u=$_POST['uname'];
    $p=$_POST['pass'];

    if($u=="admin" && $p=="123")
    {
        $_SESSION['user']=$u;
        header("location:welcome.php");
    }
    else
    {
        $_SESSION['cnt']=$_SESSION['cnt']+1;
        if($_SESSION['cnt']>=3)
        {
            echo "Error message";
            exit();
        }
        else
        {
            echo "Invalid username or password<br>";
            echo "Remaining chances = ".(3-$_SESSION['cnt']);
        }
    }
}
?>
<html>
<body>
<form method="post">
Username : <input type="text" name="uname"><br><br>
Password : <input type="password" name="pass"><br><br>
<input type="submit" name="submit" value="Login">
</form>
</body>
</html>


<!-- 

welcome.php


<?php
session_start();
?>
<html>
<body>
<?php
echo "<h3>Welcome message</h3>";
?>
<form>
Enter City : <input type="text" name="city"><br><br>
<input type="submit" value="Submit">
</form>
</body>
</html>


-->


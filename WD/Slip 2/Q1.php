<?php
// Slip 2
// Q. 1) Write a PHP script to change the preferences of your web page like font style, font size, font color,
// background color using cookie. Display selected setting on next web page and actual implementation
// (with new settings) on third page (Use Cookies). [Marks 15]

if(isset($_POST['submit']))
{
    setcookie("style", $_POST['style'], time()+3600);
    setcookie("size", $_POST['size'], time()+3600);
    setcookie("color", $_POST['color'], time()+3600);
    setcookie("bgcolor", $_POST['bgcolor'], time()+3600);
    header("location:Q1page2.php");
}
?>
<html>
<body>
<form method="post">
Enter Font Style :
<select name="style">
    <option value="Arial">Arial</option>
    <option value="Times New Roman">Times New Roman</option>
    <option value="Courier New">Courier New</option>
</select>
<br><br>

Enter Font Size :
<input type="text" name="size">
<br><br>

Enter Font Color :
<input type="text" name="color">
<br><br>

Enter Background Color :
<input type="text" name="bgcolor">
<br><br>

<input type="submit" name="submit" value="Save">
</form>
</body>
</html>

<!--

Q1page2.php Slip 2:-

<?php
?>
<html>
<body>
<?php
echo "Font Style = ".$_COOKIE['style']."<br>";
echo "Font Size = ".$_COOKIE['size']."<br>";
echo "Font Color = ".$_COOKIE['color']."<br>";
echo "Background Color = ".$_COOKIE['bgcolor']."<br>";
?>
<br>
<a href="Q1page3.php">apply settings</a>
</body>
</html>



Q1page3.php Slip 2:- 


<?php
?>
<html>
<body style="font-family:<?php echo $_COOKIE['style']; ?>;
font-size:<?php echo $_COOKIE['size']; ?>px;
color:<?php echo $_COOKIE['color']; ?>;
background-color:<?php echo $_COOKIE['bgcolor']; ?>;">

<h3>shows the selected settings</h3>
<p>Welcome.</p>

</body>
</html>

-->

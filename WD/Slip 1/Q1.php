<?php
// Q1) Write a PHP script to keep track of number of times the web page has been accessed
// (Use Session Tracking)

session_start();

if(isset($_SESSION['count']))
{
    $_SESSION['count'] = $_SESSION['count'] + 1;
}
else
{
    $_SESSION['count'] = 1;
}

echo "<h3>Page Access Counter Using Session</h3>";
echo "You have accessed this page " . $_SESSION['count'] . " times.";
?>

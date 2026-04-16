<?php

// Slip 24
// Q. 1) Write a PHP script to create student.xml file which contains student roll no, name, address, college
// and course. Print students detail of specific course in tabular format after accepting course as input.
// [Marks 15]

if(isset($_POST['submit']))
{
    $course = $_POST['course'];
    $xml = simplexml_load_file("student.xml");

    echo "<table border=1>";
    echo "<tr><th>Roll No</th><th>Name</th><th>Address</th><th>College</th><th>Course</th></tr>";

    foreach($xml->student as $s)
    {
        if($s->course == $course)
        {
            echo "<tr>";
            echo "<td>".$s->rollno."</td>";
            echo "<td>".$s->name."</td>";
            echo "<td>".$s->address."</td>";
            echo "<td>".$s->college."</td>";
            echo "<td>".$s->course."</td>";
            echo "</tr>";
        }
    }

    echo "</table>";
}
?>
<html>
<body>
<form method="post">
Enter Course : <input type="text" name="course"><br><br>
<input type="submit" name="submit" value="Show">
</form>
</body>
</html>





<!--student.xml-- seperate File > 

<!--

<?xml version="1.0" encoding="UTF-8"?>
<students>
    <student>
        <rollno>1</rollno>
        <name>Amit</name>
        <address>Pune</address>
        <college>SP College</college>
        <course>BScCS</course>
    </student>
    <student>
        <rollno>2</rollno>
        <name>Neha</name>
        <address>Nashik</address>
        <college>Fergusson</college>
        <course>BScCS</course>
    </student>
    <student>
        <rollno>3</rollno>
        <name>Rahul</name>
        <address>Mumbai</address>
        <college>Modern</college>
        <course>BCA</course>
    </student>
    <student>
        <rollno>4</rollno>
        <name>Pooja</name>
        <address>Satara</address>
        <college>SP College</college>
        <course>MScCS</course>
    </student>
    <student>
        <rollno>5</rollno>
        <name>Sneha</name>
        <address>Kolhapur</address>
        <college>Modern</college>
        <course>BScCS</course>
    </student>
</students>

--> 


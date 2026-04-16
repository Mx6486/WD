<?php
// Slip 23 Student_model.php (Seperate File)


// Q. 1) Create a table student having attributes(rollno, name, class) containing atleast 5 records .
// Using codeigniter, display all its records. [Marks 15]

class Student_model extends CI_Model
{
    function get_data()
    {
        $query = $this->db->get('student');
        return $query->result();
    }
}
?>


/*
// Slip 23 Student.php (Controller) (Seperate File)



<?php

class Student extends CI_Controller
{
    function index()
    {
        $this->load->model('Student_model');
        $data['records'] = $this->Student_model->get_data();
        $this->load->view('student_view', $data);
    }
}
?>


// Slip 23 student_view.php (Seperate File)


<?php
?>
<html>
<body>
<table border="1">
<tr>
<th>Roll No</th>
<th>Name</th>
<th>Class</th>
</tr>

<?php
foreach($records as $row)
{
    echo "<tr>";
    echo "<td>".$row->rollno."</td>";
    echo "<td>".$row->name."</td>";
    echo "<td>".$row->class."</td>";
    echo "</tr>";
}
?>
</table>
</body>
</html>


//-- Slip 23 student.sql (Seperate File)


create table student(
    rollno int,
    name varchar(20),
    class varchar(20)
);

insert into student values(1,'Amit','TYBSc');
insert into student values(2,'Neha','TYBSc');
insert into student values(3,'Rahul','TYBCA');
insert into student values(4,'Pooja','TYBSc');
insert into student values(5,'Sneha','TYBCA');



*/

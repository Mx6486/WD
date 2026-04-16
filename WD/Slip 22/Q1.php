<?php
// Slip 22 Student_model.php (Seperate File)

// Q. 1) Create a table student having attributes(rollno, name, class). Using codeigniter, connect to the
// database and insert 5 records in it. [Marks 15]

class Student_model extends CI_Model
{
    function insert_data()
    {
        $data = array(
            array('rollno'=>1,'name'=>'Amit','class'=>'TYBSc'),
            array('rollno'=>2,'name'=>'Neha','class'=>'TYBSc'),
            array('rollno'=>3,'name'=>'Rahul','class'=>'TYBCA'),
            array('rollno'=>4,'name'=>'Pooja','class'=>'TYBSc'),
            array('rollno'=>5,'name'=>'Sneha','class'=>'TYBCA')
        );

        $this->db->insert_batch('student', $data);
    }
}
?>

/* 

<?php

// Slip 22 Student.php (Controller (Seperate File)) 

// Q. 1) Create a table student having attributes(rollno, name, class). Using codeigniter, connect to the
// database and insert 5 records in it. [Marks 15]

class Student extends CI_Controller
{
    function index()
    {
        $this->load->model('Student_model');
        $this->Student_model->insert_data();
        echo "Records inserted successfully";
    }
}
?>

*/


/*
-- Slip 22 student.sql (Seperate File)

-- Q. 1) Create a table student having attributes(rollno, name, class). Using codeigniter, connect to the
-- database and insert 5 records in it. [Marks 15]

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

/*

Q1
Create database and run student.sql
Place files in CodeIgniter:
Model → Student_model.php
Controller → Student.php
Configure database in CodeIgniter
Run:
http://localhost/project/index.php/student

*/

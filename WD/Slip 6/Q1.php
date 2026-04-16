<?php
// Slip 6
// Q. 1) Write PHP script to read “book.xml” file into simpleXML object. Display attributes and elements.
// ( simple_xml_load_file() function ) [Marks 15]

$xml = simplexml_load_file("book.xml");

foreach($xml->book as $b)
{
    echo "Book No = ".$b->bookno."<br>";
    echo "Book Name = ".$b->bookname."<br>";
    echo "Author = ".$b->authorname."<br>";
    echo "Price = ".$b->price."<br>";
    echo "Year = ".$b->year."<br><br>";
}
?>

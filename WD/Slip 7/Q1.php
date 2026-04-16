<?php
// Slip 7
// Q. 1) Write a PHP script to read “Movie.xml” file and print all MovieTitle and ActorName of file using
// DOMDocument Parser. “Movie.xml” file should contain following information with at least 5 records
// with values. MovieInfoMovieNo, MovieTitle, ActorName ,ReleaseYear [Marks 15]

//movie.php


$dom = new DomDocument();
$dom->load("Movie.xml");

$title = $dom->getElementsByTagName("MovieTitle");
$actor = $dom->getElementsByTagName("ActorName");

for($i=0; $i<$title->length; $i++)
{
    echo "Movie Title = ".$title->item($i)->textContent."<br>";
    echo "Actor Name = ".$actor->item($i)->textContent."<br><br>";
}
?>


<!--
Movie.xml Slip 7 (seperate file) 

<?xml version="1.0" encoding="UTF-8"?>
<MovieInfo>
    <movie>
        <MovieNo>1</MovieNo>
        <MovieTitle>Jawan</MovieTitle>
        <ActorName>Shahrukh</ActorName>
        <ReleaseYear>2023</ReleaseYear>
    </movie>
    <movie>
        <MovieNo>2</MovieNo>
        <MovieTitle>Pushpa</MovieTitle>
        <ActorName>Allu Arjun</ActorName>
        <ReleaseYear>2021</ReleaseYear>
    </movie>
    <movie>
        <MovieNo>3</MovieNo>
        <MovieTitle>Dangal</MovieTitle>
        <ActorName>Aamir Khan</ActorName>
        <ReleaseYear>2016</ReleaseYear>
    </movie>
    <movie>
        <MovieNo>4</MovieNo>
        <MovieTitle>RRR</MovieTitle>
        <ActorName>Ram Charan</ActorName>
        <ReleaseYear>2022</ReleaseYear>
    </movie>
    <movie>
        <MovieNo>5</MovieNo>
        <MovieTitle>Pathan</MovieTitle>
        <ActorName>Shahrukh</ActorName>
        <ReleaseYear>2023</ReleaseYear>
    </movie>
</MovieInfo>


-->

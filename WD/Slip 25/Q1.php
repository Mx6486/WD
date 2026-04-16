<?php

// Slip 25
// Q. 1) Write a script to create “cricket.xml” file with multiple elements as shown below:
// <CricketTeam>
// <Team country=”Australia”>
// <player>____</player>
// <runs>______</runs>
// <wicket>____</wicket>
// </Team>
// </CricketTeam>
// Write a script to add multiple elements in “cricket.xml” file of category, country=”India”. [Marks 15]

$xml = simplexml_load_file("cricket.xml");

$team = $xml->addChild("Team");
$team->addAttribute("country","India");
$team->addChild("player","Virat");
$team->addChild("runs","12000");
$team->addChild("wicket","4");

$team = $xml->addChild("Team");
$team->addAttribute("country","India");
$team->addChild("player","Rohit");
$team->addChild("runs","10000");
$team->addChild("wicket","8");

$xml->asXML("cricket.xml");

echo "Elements added successfully";
?>


<!-- Slip 25  Seperate file cricket.xml -->
<!-- 

<?xml version="1.0" encoding="UTF-8"?>
<CricketTeam>
    <Team country="Australia">
        <player>Warner</player>
        <runs>5500</runs>
        <wicket>25</wicket>
    </Team>
    <Team country="Australia">
        <player>Smith</player>
        <runs>6200</runs>
        <wicket>15</wicket>
    </Team>
</CricketTeam>

-->

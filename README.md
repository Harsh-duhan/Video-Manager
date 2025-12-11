YouTube Video Manager
This is a simple command-line interface (CLI) application written in Python to manage a list of favorite YouTube videos. It allows users to view, add, update, and delete video entries, storing the data in a local JSON file (youtube.txt).

Features:
1) View All Videos: Display a numbered list of all saved videos, including their names and durations.

2) Add New Video: Add a new video entry by providing a name and duration.

3) Update Video: Modify the name and/or duration of an existing video using its index number.

4) Delete Video: Remove a video entry using its index number.

5) Persistent Storage: Data is saved to and loaded from a local file (youtube.txt) using JSON serialization.

:- Getting Started
Prerequisites
You need Python 3.x installed on your system to run this application.

Installation
Clone the repository (or download the Video_Manager.py file):

Bash

git clone <your-repository-url>
cd youtube-video-manager-project
No extra dependencies are required. The script uses Python's built-in json module.

How to Run
Open your terminal or command prompt.

Navigate to the directory where you saved Video_Manager.py.

Execute the script using the Python interpreter:

Bash

python Video_Manager.py
:= Usage
When you run the script, a menu will be displayed, prompting you to enter a choice from 1 to 5:

1. ALL videos
2. Add videos
3. update the video
4. Delete the video
5. Exit the app
enter your choice:
1. View All Videos
Enter 1 to see the current list of videos:

**************************************************
1. Name: Python Basics, Duration: 10:30
2. Name: Django Tutorial, Duration: 45:00
**************************************************
2. Add Video
Enter 2 to add a new video:

enter video name: Machine Learning Intro
enter video time: 25:00

3. Update Video
Enter 3, and the app will first show the current list. Enter the number corresponding to the video you want to change:

enter the video number to update: 2
enter the new video name: Django Advanced Features
enter the new video time: 50:00
4. Delete Video
Enter 4, view the list, and then enter the number of the video to delete:

enter the video number for delete: 1
5. Exit the App
Enter 5 to close the application. All changes are saved automatically after every add, update, or delete operation.

File Structure:
Video_Manager.py: The main Python script containing the application logic.

youtube.txt: (Generated automatically) The JSON file used to store video data persistently.

:- How it Works (Technical Details)
The application uses a simple pattern for data persistence:

load_data(): Reads data from youtube.txt. If the file doesn't exist, it starts with an empty list.

helper(): Writes the current list of videos back to youtube.txt after any modification.

The main while loop handles the user menu and calls functions like fav_videos (add), update_videos, and delete_videos to modify the list, which then calls helper() to save the changes.

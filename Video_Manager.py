import json

def load_data():
    try:
        with open('youtube.txt','r') as file:
            return  json.load(file)        
    except FileNotFoundError:
        return []
    
def helper(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file)

def all_videos(videos):
    print("\n","*"*50)
    for index, videos in enumerate(videos, start=1):
        print(f"{index}. Name: {videos['name']}, Duration: {videos['time']}")
    print("\n","*"*50)

def fav_videos(videos):
    name = input("enter video name: ")
    time = input("enter video time: ")
    videos.append({'name':name, 'time':time})
    helper(videos)

def update_videos(videos):
    all_videos(videos)
    update = int(input("enter the video number to update: "))

    if 1<= update <= len(videos):
        name= input("enter the new video name: ")
        time= input("enter the new video time: ")
        videos[update-1]= {'name':name, 'time':time}
        helper(videos)
    else:
        print("invalid index , enter again")

def delete_videos(videos):
    all_videos(videos)
    delete = int(input("enter the video number for delete: "))

    if 1<= delete <= len(videos):
        del videos[delete-1]
        helper(videos)
    else:
        print("invalid video data index ")

def exit_app(videos):
    pass

def main():
    videos = load_data()
    while True:
        print("1. ALL videos")
        print("2. Add videos")
        print("3. update the video")
        print("4. Delete the video")
        print("5. Exit the app")
        choice = input("enter your choice: ")
        
        match choice:
            case '1':
                all_videos(videos)
            case '2':
                fav_videos(videos)
            case '3':
                update_videos(videos)
            case '4':
                delete_videos(videos)
            case '5':
                break
            case _:
                print("invalid number")

if __name__ == "__main__":
    main()


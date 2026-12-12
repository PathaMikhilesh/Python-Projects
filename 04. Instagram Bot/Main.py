# pip install instabot ---> in cmd
# python -m pip install instabot ----> if above command wont wont then use this command.

from instabot import Bot

bot=Bot()

bot.login(username="your_username", password="your_password")
# replace "your_username" and "your_password" with your Instagram credentials.

bot.follow("username_to_follow")
# replace "username_to_follow" with the username of the account you want to follow.

bot.upload_photo("path_to_photo.jpg", caption="Your caption here")
# replace "path_to_photo.jpg" with the path to the photo you want to upload and
# "Your caption here" with the caption you want to add to the photo.

bot.unfollow("username_to_unfollow")
# replace "username_to_unfollow" with the username of the account you want to unfollow

bot.send_message("Your message here", ["username1", "username2"])
# replace "Your message here" with the message you want to send and
# ["username1", "username2"] with a list of usernames you want to send the message to.


followers=bot.get_user_followers("your_username")
for follower in followers:
    print(bot.get_user_info(follower))
# replace "your_username" with your Instagram username to get a list of your followers.

following=bot.get_user_following("your_username")
for user in following:
    print(bot.get_user_info(user))
# replace "your_username" with your Instagram username to get a list of accounts you are following.

bot.logout()
# This will log you out of your Instagram account after performing the actions above.
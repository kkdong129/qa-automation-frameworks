# -*- coding:utf-8 -*- #
from appium import webdriver as appium_webdriver
#import HtmlTestRunner
from selenium import webdriver as selenium_webdriver
import unittest
import os
import time
from time import sleep
import base64
from selenium.common.exceptions import NoSuchElementException

#전달받은 element를 검색합니다. (단일의 element)
def Search_Element(obj, element_attribute, element_attribute_value):
	obj.implicitly_wait(10)
	if (element_attribute == 'link_text'):
		obj = obj.find_element_by_link_text(element_attribute_value)
		return obj
	elif (element_attribute == 'class_name'):
		obj = obj.find_element_by_class_name(element_attribute_value)
		return obj
	elif (element_attribute == 'name'):
		obj = obj.find_element_by_name(element_attribute_value)
		return obj
	elif (element_attribute == 'xpath'):
		obj = obj.find_element_by_xpath(element_attribute_value)
		return obj
	elif (element_attribute == 'id'):
		obj = obj.find_element_by_id(element_attribute_value)
		return obj
	else:
		print('검색에 필요한 Element 유형(%s)을 찾지 못했습니다.' %element_attribute)
		return None

#전달받은 elements를 검색합니다. (복수의 elements)
def Search_Elements(obj, elements_attribute, elements_attribute_value, xpath_contains_text=None):
	obj.implicitly_wait(10)
	if (elements_attribute == 'link_text'):
		obj = obj.find_elements_by_link_text(elements_attribute_value)
		return obj
	elif (elements_attribute == 'class_name'):
		obj = obj.find_elements_by_class_name(elements_attribute_value)
		return obj
	elif (elements_attribute == 'name'):
		obj = obj.find_elements_by_name(elements_attribute_value)
		return obj
	elif (elements_attribute == 'xpath'):
		obj = obj.find_elements_by_xpath(elements_attribute_value+xpath_contains_text)
		return obj
	elif (elements_attribute == 'id'):
		obj = obj.find_elements_by_id(elements_attribute_value)
		return obj
	else:
		print('검색에 필요한 Elements 유형(%s)을 찾지 못했습니다.' %elements_attribute)
		return None

#전달받은 object의 위치에 input_info를 입력합니다.
def Object_SendKeys(obj, input_info):
    if (obj != None):
        obj.send_keys(input_info)
    else:
        print('해당 영역에 키를 입력하지못했습니다.')

def Object_Click(obj):
    if (obj != None):
          obj.click()
    else:
        print('해당 요소를 클릭하지못했습니다.')

def Object_Submit(obj):
    if (obj != None):
          obj.submit()
    else:
        print('해당 요소를 클릭하지못했습니다.')

result = None

def Result_Reset():
	global result
	result = None

def Result_Change(boolean):
	global result
	result = boolean
	return result

def Screen_Recoring(obj, video_name, status):
	if (status == 'start'):
		obj.start_recording_screen()
	elif (status == 'end'):
		video_rawdata = obj.stop_recording_screen()
		video_name = video_name + time.strftime("_%Y%m%d%H%M%S")
		filepath = os.path.join('/Users/damon/Desktop/Test_Records', video_name+'.mp4')

		with open(filepath,"wb") as fd:
			fd.write(base64.b64decode(video_rawdata))

def suite():
    suite = unittest.TestSuite()
    suite.addTest(())
    suite.addTest(())
    suite.addTest(())
    return suite

#클라이언트 테스트 작업을 위한 클라이언트 객체를 생성합니다. desired_capabilities에 연결된 디바이스의 정보를 입력해줍니다.
client = appium_webdriver.Remote(command_executor = 'http://127.0.0.1:4723/wd/hub',
            desired_capabilities =
            {
                'platformName': 'Android',
                'platformVersion': '9.0',
                'deviceName': 'Galaxy S8',
                'automationName': 'appium',
                'appPackage': 'com.packageName',
                'appActivity': 'com.packageName.android.presentation.login.LoginActivity',
                'udid': 'udid',
				'noReset': 'True'
            })

sleep(10)

class Login_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client,'Login_Test','start')
		user_account = raw_input('email id,pw: ').split(',')
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/signInButton'))
		Object_SendKeys(Search_Element(client, 'id', 'com.packageName.android:id/mEmailView'),user_account[0])
		Object_SendKeys(Search_Element(client, 'id','com.packageName.android:id/mPasswordView'), user_account[1])
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/signInButton'))
		#Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/primary_button'))

		try:
			if Search_Element(client, 'id', 'com.packageName.android:id/tv_ok'):
				Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/tv_ok'))
		except:
			pass

		#com.android.packageinstaller:id/permission_allow_button 권한허용팝업 > 허용하기 버튼 > 팝업의 허용버튼
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('기존 이메일 계정 로그인 확인.')
		else:
			Screen_Recoring(client,'Login_Test','end')
			print('%s: 기존 이메일 계정 로그인에 실패했습니다.' %result)
		Result_Reset()

	def test_Login(self):
		checklist_xpath = [
		#'com.packageName.android:id/iconView'
		'/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[1]/android.widget.RelativeLayout/android.widget.TextView',
		'/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[2]/android.widget.RelativeLayout/android.widget.TextView',
		'/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[3]/android.widget.RelativeLayout/android.widget.TextView',
		'/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[4]/android.widget.RelativeLayout/android.widget.TextView'
		]
		try:
			for index in range(len(checklist_xpath)):
				print(checklist_xpath[index])
				assert client.find_element_by_xpath(checklist_xpath[index]).is_displayed() is True
				Result_Change(True)
		except NoSuchElementException:
			print('NoSuchElementException: %s' %checklist_xpath[index])
			Result_Change(False)
		except AssertionError:
			print('AssertionError: %s' %checklist_xpath[index])
			Result_Change(False)

class FriendsList_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client,'FriendsList_Test','start')
		Object_Click(Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[1]/android.widget.RelativeLayout/android.widget.TextView'))
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('친구 리스트 진입 확인.')
		else:
			Screen_Recoring(client,'FriendsList_Test','end')
			print('%s: 친구 리스트 진입에 실패했습니다.' %result)
		Result_Reset()

	def test_FriendsList(self):
		checklist_id = [
		'com.packageName.android:id/appBarTitle',
		'com.packageName.android:id/myProfileFrame',
		'com.packageName.android:id/myProfileImage',
		'com.packageName.android:id/myProfileName',
		'com.packageName.android:id/locationImage',
		'com.packageName.android:id/locationName',
		'com.packageName.android:id/friendListSectionName'
		]
		try:
			for index in range(len(checklist_id)):
				assert client.find_element_by_id(checklist_id[index]).is_displayed() is True
				Result_Change(True)
		except NoSuchElementException:
			print('NoSuchElementException: %s' %checklist_id[index])
			Result_Change(False)
		except AssertionError:
			print('AssertionError: %s' %checklist_id[index])
			Result_Change(False)

class MyProfile_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client,'MyProfile_Test','start')
		Object_Click(Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[1]/android.widget.RelativeLayout/android.widget.TextView'))
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/myProfileFrame'))
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('내프로필 확인.')
		else:
			Screen_Recoring(client,'MyProfile_Test','end')
			print('%s: 내프로필 확인에 실패했습니다.' %result)
		Result_Reset()

	def test_Myprofile(self):
		checklist_id = [
		'com.packageName.android:id/profileImageView',
		'com.packageName.android:id/coverProfileImageView',
		'com.packageName.android:id/closeButton',
		'com.packageName.android:id/nameGroup',
		'com.packageName.android:id/interestView',
		'com.packageName.android:id/locationImage',
		'com.packageName.android:id/locationName',
		'com.packageName.android:id/editProfileImageButton',
		'com.packageName.android:id/myCoolPointButton',
		'com.packageName.android:id/interestTitleView',
		'com.packageName.android:id/addInterestButton'
		]
		try:
			for index in range(len(checklist_id)):
				assert client.find_element_by_id(checklist_id[index]).is_displayed() is True
				Result_Change(True)
		except NoSuchElementException:
			print('NoSuchElementException: %s' %checklist_id[index])
			Result_Change(False)
		except AssertionError:
			print('AssertionError: %s' %checklist_id[index])
			Result_Change(False)
#android:id/message
#android:id/button1

class FriendsProfile_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client,'FriendsProfile_Test','start')
		Object_Click(Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[1]/android.widget.RelativeLayout/android.widget.TextView'))
		if Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[3]'):
			Object_Click(Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[3]'))
		else:
			print('리스트에 친구가 없네요.')
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('친구 프로필 확인.')
		else:
			Screen_Recoring(client,'FriendsProfile_Test','end')
			print('%s: 친구 프로필 확인에 실패했습니다.' %result)
		Result_Reset()

	def test_FriendsProfile(self):
		checklist_id = [
		'com.packageName.android:id/profileImageView',
		'com.packageName.android:id/closeButton',
		'com.packageName.android:id/nameGroup',
		'com.packageName.android:id/nameGroup',
		'com.packageName.android:id/favoriteButton',
		'com.packageName.android:id/settingButton',
		'com.packageName.android:id/chatButton',
		'com.packageName.android:id/videoCallButton',
		'com.packageName.android:id/coolPointButton'
		]
		try:
			for index in range(len(checklist_id)):
				assert client.find_element_by_id(checklist_id[index]).is_displayed() is True
				Result_Change(True)
		except NoSuchElementException:
			print('NoSuchElementException: %s' %checklist_id[index])
			Result_Change(False)
		except AssertionError:
			print('AssertionError: %s' %checklist_id[index])
			Result_Change(False)

class SendingMessage_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client,'SendingMessage_Test','start')
		Object_Click(Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[1]/android.widget.RelativeLayout/android.widget.TextView'))

		if Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[3]'):
			Object_Click(Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[3]'))
		else:
			print('리스트에 친구가 없습니다.')

		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/chatButton'))
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/action_settings'))
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/exit'))
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/button1'))

		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/chatButton'))
		Object_SendKeys(Search_Element(client, 'id', 'com.packageName.android:id/inputMessage'), 'test_)(*&^%$#@!')
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/sendMessageButton'))
		Result_Reset()

	def tearDown(self):
		#Object_Click(Search_Element(client, 'id', ''))
		if (result):
			print('메세지 발신 동작 확인.')
			client.close_app()
		else:
			Screen_Recoring(client,'SendingMessage_Test','end')
			client.close_app()
			print('%s: 기대결과와 다릅니다. 대화방은 유지합니다.' %result)
		Result_Reset()

	def test_SendingMessage(self):
		checklist_id = [
		'com.packageName.android:id/text_bubble',
		'com.packageName.android:id/chat_msg',
		'com.packageName.android:id/date_line_start',
		'com.packageName.android:id/date_stamp',
		'com.packageName.android:id/date_line_end',
		'com.packageName.android:id/appBarPeerProfileImage',
		'com.packageName.android:id/appBarPeerName',
		'com.packageName.android:id/appBarPeerClockText',
		'com.packageName.android:id/inputMessage'
		]
		#'com.packageName.android:id/imageview_send_failed'

		try:
			for index in range(len(checklist_id)):
				assert client.find_element_by_id(checklist_id[index]).is_displayed() is True
				Result_Change(True)
		except NoSuchElementException:
			print('NoSuchElementException: %s' %checklist_id[index])
			Result_Change(False)
		except AssertionError:
			print('AssertionError: %s' %checklist_id[index])
			Result_Change(False)

		try:
			if client.find_element_by_id('com.packageName.android:id/imageview_send_failed').is_displayed():
				print('대화방내에서 발신에 실패한 아이콘을 찾았습니다.')
				Result_Change(False)
		except NoSuchElementException:
			pass

if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(suite())

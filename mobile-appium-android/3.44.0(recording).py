# -*- coding:utf-8 -*- #
from appium import webdriver as appium_webdriver
#import HtmlTestRunner
from selenium import webdriver as selenium_webdriver
import unittest
import os
from time import sleep
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import TimeoutException
import time
from testfunctions import *
from And_App_Locators_dic import *

device_no = Connect_Device()
print(device_no)
appPackageName='com.packageName.android'

#클라이언트 테스트 작업을 위한 클라이언트 객체를 생성합니다. desired_capabilities에 연결된 디바이스의 정보를 입력해줍니다.
appPackageName='com.packageName.android'
client = appium_webdriver.Remote(command_executor = 'http://0.0.0.0:4723/wd/hub',
            desired_capabilities =
            {
                'platformName': 'Android',
                'deviceName': 'QA',
                'automationName': 'appium',
                'appPackage': appPackageName,
                'appActivity': 'com.packageName.android.presentation.login.LoginActivity',
                'udid': device_no,
                'noReset': 'True'
            })

#테스트 결과를 판단하는 전역변수 result
result = None

#전역변수 result 초기화
def Result_Reset():
	global result
	result = None
	return result

#전역변수 result를 지정한 boolean값으로 변경
def Result_Change(boolean_result):
	global result
	result = boolean_result
	return result

#Testcase suite
def suite():
   suite = unittest.TestSuite()
   suite.addTest(Login_Test('test_Login'))
   suite.addTest(FriendsList_Test('test_FriendsList'))
   suite.addTest(MyProfile_Test('test_Myprofile'))
   suite.addTest(FriendsProfile_Test('test_FriendsProfile'))
   suite.addTest(SendingMessage_Test('test_SendingMessage'))
   suite.addTest(Discover_View_Test('test_Discover_View'))
   suite.addTest(History_EmptyView_Test('test_History_EmptyView'))
   #suite.addTest(HistoryList_Test('test_HistoryList'))
   suite.addTest(Payment_Gem_Test('test_Payment_Gem'))
   #suite.addTest(Logout_Test('test_Logout'))
   #suite.addTest()
   return suite

sleep(10)

#android:id/message
#android:id/button1
Screen_Recoring(client,'Appium_Test','start')

class Login_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client,'Login_Test','start')
		#user_account = raw_input('email id,pw: ').split(',')
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/signInButton'))
		Object_SendKeys(Search_Element(client, 'id', 'com.packageName.android:id/mEmailView'),'test@test.com')#user_account[0])
		Object_SendKeys(Search_Element(client, 'id','com.packageName.android:id/mPasswordView'),'test')#user_account[1])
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
			client.close_app()
			print('%s: 기존 이메일 계정 로그인에 실패했습니다.' %result)
		Result_Reset()

	def test_Login(self):
		checklist_id = [
		'com.packageName.android:id/iconView'
		#'/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[1]/android.widget.RelativeLayout/android.widget.TextView',
		#'/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[2]/android.widget.RelativeLayout/android.widget.TextView',
		#'/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[3]/android.widget.RelativeLayout/android.widget.TextView',
		#'/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[4]/android.widget.RelativeLayout/android.widget.TextView'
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

class FriendsList_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client,'FriendsList_Test','start')
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/iconView'))
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('친구 리스트 진입 확인.')
		else:
			Screen_Recoring(client,'FriendsList_Test','end')
			client.close_app()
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
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/iconView'))
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/myProfileFrame'))
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('내프로필 확인.')
		else:
			Screen_Recoring(client,'MyProfile_Test','end')
			client.close_app()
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

class FriendsProfile_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client,'FriendsProfile_Test','start')
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/iconView'))
		if Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[3]'):
			Object_Click(Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[3]'))
		else:
			print('리스트에 친구가 없습니다.')
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('친구 프로필 확인.')
		else:
			Screen_Recoring(client,'FriendsProfile_Test','end')
			client.close_app()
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
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/iconView'))

		if Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[3]'):
			Object_Click(Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.FrameLayout/android.view.ViewGroup/androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[3]'))
		else:
			print('리스트에 친구가 없네요.')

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

class Discover_View_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client, 'Discover_View_Test', 'start')
		sleep(10)
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('디스커버(미러뷰) 확인.')
		else:
			Screen_Recoring(client,'Discover_View_Test','end')
			client.close_app()
			print('%s: 디스커버(미러뷰) 확인에 실패했습니다.' %result)
		Result_Reset()

	def test_Discover_View(self):
		checklist_id = [
		'com.packageName.android:id/matchViewPager',
		'com.packageName.android:id/root',
		'com.packageName.android:id/fragment_container',
		'com.packageName.android:id/tabLayout'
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

class History_EmptyView_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client, 'History_EmptyView_Test', 'start')
		Object_Click(Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[3]/android.widget.RelativeLayout/android.widget.TextView'))
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('목록이 없는 지난대화상대화면 확인.')
		else:
			Screen_Recoring(client,'History_EmptyView_Test','end')
			client.close_app()
			print('%s: 목록이 없는 지난대화상대화면 확인에 실패했습니다.' %result)
		Result_Reset()

	def test_History_EmptyView(self):
		checklist_id = [
		'com.packageName.android:id/empty_background',
		'com.packageName.android:id/empty_message',
		'com.packageName.android:id/startDiscoverButton',
		'com.packageName.android:id/empty_discover_guideline',
		'com.packageName.android:id/appBarFriendInviteButton',
		'com.packageName.android:id/appBarTitle',
		'com.packageName.android:id/appBarSettingsButton'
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

class HistoryList_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client, 'HistoryList_Test', 'start')
		Object_Click(Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.view.ViewGroup/android.widget.HorizontalScrollView/android.widget.LinearLayout/androidx.appcompat.app.a.c[3]/android.widget.RelativeLayout/android.widget.TextView'))
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('목록이 있는 지난대화상대화면 확인.')
		else:
			Screen_Recoring(client,'HistoryList_Test','end')
			client.close_app()
			print('%s: 목록이 있는 지난대화상대화면 확인에 실패했습니다.' %result)
		Result_Reset()

	def test_HistoryList(self):
		checklist_id = [
		'com.packageName.android:id/border',
		'com.packageName.android:id/peer_profile_image',
		'com.packageName.android:id/page_lastchat_btn_report',
		'com.packageName.android:id/page_lastchat_btn_delete',
		'com.packageName.android:id/page_lastchat_bottom_layout',
		'com.packageName.android:id/page_lastchat_username',
		'com.packageName.android:id/page_lastchat_location',
		'com.packageName.android:id/locationImage',
		'com.packageName.android:id/locationName',
		'com.packageName.android:id/page_lastchat_date',
		'com.packageName.android:id/page_lastchat_btn_cool',
		'com.packageName.android:id/page_lastchat_start_chat_layout',
		'com.packageName.android:id/page_lastchat_send_message_text',
		'com.packageName.android:id/appBarFriendInviteButton',
		'com.packageName.android:id/appBarTitle',
		'com.packageName.android:id/appBarSettingsButton'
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

class Payment_Gem_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client, 'Payment_Gem_Test', 'start')
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/iconView'))
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/appBarSettingsButton'))
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/morePurchaseGemsItem'))

		try:
			if Search_Element(client, 'id', 'com.packageName.android:id/message'):
				Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/button1'))
				print('젬샵에 정상적으로 진입하지 못했습니다.')

		except NoSuchElementException:
			pass
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('500젬 구매 성공 확인.')
		else:
			Screen_Recoring(client,'Payment_Gem_Test','end')
			client.close_app()
			print('%s: 500젬 구매에 실패했습니다.' %result)
		Result_Reset()

	def test_Payment_Gem(self):
		try:
			my_gem = Search_Element(client, 'id', 'com.packageName.android:id/appBarMyGemCount')
			my_gem = my_gem.text.replace(",","") #수정할문장 replace()
			before_gem = int(my_gem)
			print('before: %d' %before_gem)
			Object_Click(Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.RelativeLayout/androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[1]'))
			sleep(10)
			Object_Click(Search_Element(client, 'xpath', '//android.widget.Button[@content-desc="원클릭 구매"]'))
			sleep(10)
			purchased = Search_Element(client, 'xpath', '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.RelativeLayout/androidx.recyclerview.widget.RecyclerView/android.view.ViewGroup[1]/android.widget.TextView[1]')
			purchased_gem = int(purchased.text)
			my_gem = Search_Element(client, 'id', 'com.packageName.android:id/appBarMyGemCount')
			my_gem = my_gem.text.replace(",","")
			after_gem = int(my_gem)
			print('after: %d' %after_gem)
			print('purchased_gem: %d' %purchased_gem)

			assert ((after_gem-before_gem)==purchased_gem) is True
			Result_Change(True)

		except:
			print('500젬 구매 과정에서 이슈가 생겨 구매에 실패하였습니다.')
			Result_Change(False)

class Logout_Test(unittest.TestCase):
	def setUp(self):
		client.launch_app()
		Screen_Recoring(client, 'Logout_Test', 'start')
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/iconView'))
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/appBarSettingsButton'))
		sleep(5)
		#driver.swipe(start_x, start_y, end_x, end_y, duration(unit:ms))
		#화면은 상대좌표로 왼쪽 상단이 (0, 0) duration은 지속시간
		client.swipe(500, 1500, 500, 0, 500)
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/moreSignoutItem'))
		Object_Click(Search_Element(client, 'id', 'com.packageName.android:id/button1')) #button1: 로그아웃, button2: 취소
		Result_Reset()

	def tearDown(self):
		if (result):
			client.close_app()
			print('로그아웃 확인.')
		else:
			Screen_Recoring(client,'Logout_Test','end')
			client.close_app()
			print('%s: 로그아웃에 실패했습니다.' %result)
		Result_Reset()

	def test_Logout(self):
		sleep(10)
		checklist_id = [
		'com.packageName.android:id/signInButton',
		'com.packageName.android:id/termsText',
		'com.packageName.android:id/moreButton'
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

Screen_Recoring(client,'Appium_Test','end')

if __name__ == '__main__':
	runner = unittest.TextTestRunner()
	runner.run(suite())

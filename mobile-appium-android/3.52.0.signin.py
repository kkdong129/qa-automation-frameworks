# -*- coding:utf-8 -*- #
from appium import webdriver as appium_webdriver
#import HtmlTestRunner
from selenium import webdriver as selenium_webdriver
import unittest
import os
from time import sleep
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import TimeoutException
from testfuctions import *
import time
from And_App_Locators_dic import *

device_no = Connect_Device()
print(device_no)
appPackageName='com.packageName'

client = appium_webdriver.Remote(command_executor = 'http://0.0.0.0:4723/wd/hub',
            desired_capabilities =
            {
                'platformName': 'Android',
                'deviceName': 'QA',
                'automationName': 'appium',
                'appPackage': appPackageName,
                'appActivity': 'com.packageName.presentation.login.LoginActivity',
                'udid': device_no, #'ce061716384e083201', #'LGMX600Ke9b2d33c', #'192.168.2.65:5555'
                #'locale':'DE',
                #'language':'de',
                'autoGrantPermissions': True #'noReset': True 'autoGrantPermissions': True
            })

#테스트 결과를 판단하는 전역변수 result
result = None

#검색에 필요한 대기시간을 설정하는 변수
#wait = WebDriverWait(client, 60)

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
   suite.addTest(Google_signin("test_run"))
   #suite.addTest()
   return suite

sleep(5)

def Login_process(obj):
	Object_Click(Search_Element(obj, 'id', And_Azar_dic["생일입력란"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["확인버튼_1"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["가입버튼"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["인증하기버튼"]))
	#번호인증이 켜있을 경우 프로세스
	Object_Click(Search_Element_Wait(obj, 'xpath', And_Azar_dic["번호인증_국가코드선택버튼"]))
	Object_Click(Search_Element_Wait(obj, 'xpath', And_Azar_dic["번호인증_대한민국코드버튼"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["번호인증_국가코드확인버튼"]))
	Object_SendKeys(Search_Element_Wait(obj, 'id', And_Azar_dic["번호인증_전화번호입력란"]),'01012345678')
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["인증하기버튼"]))
	Object_SendKeys(Search_Element_Wait(obj, 'id', And_Azar_dic["번호인증_전화번호입력란_1"]),'0')
	Object_SendKeys(Search_Element_Wait(obj, 'id', And_Azar_dic["번호인증_전화번호입력란_2"]),'0')
	Object_SendKeys(Search_Element_Wait(obj, 'id', And_Azar_dic["번호인증_전화번호입력란_3"]),'0')
	Object_SendKeys(Search_Element_Wait(obj, 'id', And_Azar_dic["번호인증_전화번호입력란_4"]),'0')
	Object_SendKeys(Search_Element_Wait(obj, 'id', And_Azar_dic["번호인증_전화번호입력란_5"]),'0')
	Object_SendKeys(Search_Element_Wait(obj, 'id', And_Azar_dic["번호인증_전화번호입력란_6"]),'0')
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["인증하기버튼"]))
	#튜토리얼 진행 프로세스
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["권한안내화면_확인버튼"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["관심사선택화면_확인버튼"]))
	Object_Click(Search_Element_Wait(obj, 'xpath', And_Azar_dic["관심사리스트_첫번째관심사"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["관심사선택화면_확인버튼"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["튜토리얼_다음화살표버튼"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["튜토리얼_다음화살표버튼"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["튜토리얼_다음화살표버튼"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["아자르시작하기버튼"]))
	return obj

def Delete_acount(obj):
	Object_Click(Search_Element(obj, 'xpath', And_Azar_dic["하단탭_친구"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["상단앱바_설정버튼"]))
	Swipe(obj, Screen_Size, 'Down')
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["설정_아자르소개"]))
	Swipe(obj, Screen_Size, 'Down')
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["설정_탈퇴"]))
	Object_Click(Search_Element_Wait(obj, 'id', And_Azar_dic["확인버튼_2"]))

def Assert_Run(element_attribute, check_list):
	try:
		if (element_attribute == "id"):
				for index in range(len(check_list)):
					assert client.find_element_by_id(check_list[index]).is_displayed() is True
					Result_Change(True)
		elif (element_attribute == "xpath"):
				for index in range(len(check_list)):
					assert client.find_element_by_xpath(check_list[index]).is_displayed() is True
					Result_Change(True)
		else:
			print('전달받은 인수가 id 또는 xpath 값이 아닙니다.')
			Result_Change(False)
	except NoSuchElementException:
		print('NoSuchElementException: %s' %check_list[index])
		Result_Change(False)
	except TimeoutException:
		print('TimeoutException: %s' %check_list[index])
		Result_Change(False)
	except AssertionError:
		print('AssertionError: %s' %check_list[index])
		Result_Change(False)

Screen_Size = client.get_window_size()

class Google_signin(unittest.TestCase):
	def setUp(self):
		Screen_Recoring(client, 'google_test', 'start')
		#client.launch_app()
		#Screen_Recoring(client, 'Google_Signin_Test', 'start')
		Object_Click(Search_Element_Wait(client, 'xpath', And_Azar_dic["새로운테스트서버"]))
		Object_Click(Search_Element_Wait(client, 'id', And_Azar_dic["로그인화면_다른방법으로시작하기버튼"]))

	def tearDown(self):
		if (result):
			#client.close_app()
			#client.reset()
			print('구글 계정 신규가입 완료.')
			Delete_acount(client)
			print("구글 계정 탈퇴 완료.")
		else:
			#Screen_Recoring(client,'google_signin_failed','end')
			#client.close_app()
			#client.reset()
			print('%s: 구글 계정 신규가입에 실패했습니다.' %result)
		Result_Reset()
		Screen_Recoring(client, 'google_test', 'end')

	def test_run(self):
		Object_Click(Search_Element_Wait(client, 'id', And_Azar_dic["구글로그인버튼"]))
		Object_Click(Search_Element_Wait(client, 'id', And_Azar_dic["권한화면_모든약관동의"]))
		Object_Click(Search_Element_Wait(client, 'id', And_Azar_dic["권한화면_진행버튼"]))
		try:
			Object_Click(Search_Element_Wait(client, 'id', And_gg_dic["다른계정추가버튼"], 10))
		except NoSuchElementException:
			print("No Such Element Exception")
			pass
		except TimeoutException:
			print("Timeout Exception")
			pass
		Object_SendKeys(Search_Element_Wait(client, 'xpath', And_gg_dic["입력란"]),"monda9360")
		Object_Click(Search_Element_Wait(client, 'xpath', And_gg_dic["다음버튼"]))
		try:
			if (Search_Element_Wait(client, 'xpath', And_gg_dic["이미등록된계정"], 10)):
				print("가입하려는 계정이 이미 기기에 있습니다. 테스트를 중단합니다.")
				os._exit(1)
		except NoSuchElementException:
			print("No Such Element Exception")
			pass
		except TimeoutException:
			print("Timeout Exception")
			pass
		Object_SendKeys(Search_Element_Wait(client, 'xpath', And_gg_dic["입력란"]),"dkdkdkdk1234")
		Object_Click(Search_Element_Wait(client, 'xpath', And_gg_dic["다음버튼"]))
		Object_Click(Search_Element_Wait(client, 'xpath', And_gg_dic["동의버튼"]))
		try:
			if (Search_Element_Wait(client, 'xpath', And_gg_dic["더보기버튼_1"], 60)):
				Object_Click(Search_Element_Wait(client, 'xpath', And_gg_dic["더보기버튼_1"]))
				Object_Click(Search_Element_Wait(client, 'id', And_gg_dic["구글드라이브백업버튼"]))
				Object_Click(Search_Element_Wait(client, 'xpath', And_gg_dic["동의버튼"]))
			elif (Search_Element_Wait(client, 'id', And_gg_dic["더보기버튼_2"], 60)):
				Object_Click(Search_Element_Wait(client, 'id', And_gg_dic["더보기버튼_2"]))
				Object_Click(Search_Element_Wait(client, 'id', And_gg_dic["구글드라이브백업버튼"]))
				Object_Click(Search_Element_Wait(client, 'xpath', And_gg_dic["동의버튼"]))
			else:
				pass
		except NoSuchElementException:
			print("No Such Element Exception")
			pass
		except TimeoutException:
			print("Timeout Exception")
			pass
		Login_process(client)
		sleep(3)
		print('assert start.')
		assert_list = [
		And_Azar_dic["하단탭_친구"],
		And_Azar_dic["하단탭_메세지"],
		And_Azar_dic["하단탭_지난대화상대"],
		And_Azar_dic["하단탭_친구찾기"]
		]
		Assert_Run('xpath', assert_list)
		print("테스트 완료.")

if __name__ == '__main__':
	runner = unittest.TextTestRunner()
	runner.run(suite())

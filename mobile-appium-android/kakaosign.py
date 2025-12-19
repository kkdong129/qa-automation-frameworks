# -*- coding:utf-8 -*-
'''
[Module part to test environment]
테스트에 필요한 환경을 제공하는 모듈을 임포트하는 영역입니다.
'''
import unittest #실행결과를 색상으로 보여주는 모듈입니다, import unittest를 사용해도 무방합니다.
import os #운영체제를 제어하기위한 모듈입니다.
import sys
from appium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

'''
[Users data set part to before setting]
테스트전 먼저 사용자에게 필요한 데이터를 입력받는 부분입니다.
'''
'''
test_app_path = input('테스트를 진행할 APK파일의 경로를 입력해주세요. : ') #테스트를 수행할 apk파일의 경로입니다.
test_command = input('테스트를 수행할 Appium 호스트 서버 주소를 입력해주세요. : ') #테스트를 수행하는 앱피움 호스트 서버 주소입니다.
test_device_name = input('테스트를 진행할 디바이스명을 입력해주세요. : ') #테스트를 수행하는 디바이스명 입력 부분입니다.
test_platform = input('테스트를 진행할 플랫폼을 입력해주세요.(iOS, Android) : ') #테스트를 수행하는 플랫폼 입력 부분입니다.
test_platform_version = input('테스트를 진행할 운영체제버전을 입력해주세요. : ') #테스트를 수행하는 플랫폼 버전 또는 운영체제 버전 입력 부분입니다.
test_udid = input('테스트를 진행할 다바이스의 UDID를 입력해주세요. : ') #테스트를 수행하는 디바이스의 고유장치식별번호(UDID) 입력 부분입니다.

#사용자가 입력한 테스트 정보를 바탕으로 driver 객체에 전달하여 세팅합니다.
driver = webdriver.Remote(
            command_executor = test_command,
            desired_capabilities={
                'app': test_app_path,
                'platformName': test_platform,
                'platformVersion': test_platform_version,
                'deviceName': test_device_name,
                'automationName': 'appium',
                'appPackage': 'com.packageName.android',
                'appActivity': 'com.packageName.android.LoginActivity',
                'udid': test_udid,
                'noReset': 'false'
            })
'''
#입력을 생략하는 테스트용 코드입니다.
driver = webdriver.Remote(
            command_executor='http://127.0.0.1:4723/wd/hub',
            desired_capabilities={
                'app': '.apk-file-path',
                'platformName': 'Android',
                'platformVersion': '9.0',
                'deviceName': 'Galaxy S8',
                'automationName': 'appium',
                'appPackage': 'com.packageName.android',
                'appActivity': 'com.packageName.android.LoginActivity',
                'udid': 'udid',
                'noReset': 'true'
            })

'''
[Method part to be used for test]
테스트에 사용할 전역변수 또는 메소드를 정의하는 부분입니다.
'''
result = None #테스트 메소드의 결과 값을 반환하는 Bool타입의 전역변수입니다.
errorMessage = None #테스트 도중 에러 메세지 정보를 반환하는 문자열타입의 전역변수입니다.
waitingTime = WebDriverWait(driver, 10)

def Search_And_Click(obj, element_attribute, element_attribute_value):
	'''
	객체에서 클릭이 가능한 Element(요소)를 검색하고 클릭합니다. 찾지못한 경우에는 결과값을 False로 반환하는 메소드입니다.
	element_by: 검색할 Element의 속성입니다. (Resorce ID, XPATH)
	element_path: 검색할 Element의 속성 값입니다.
	'''

	#메소드 실행전에 전역변수의 결과값을 초기화합니다.
	#global result = None
	#global errorMessage = None

    try:
        if (element_attribute == 'XPATH'):
            obj.find_element_by_xpath(element_attribute_value).click()
            global result = True
        else (element_attribute == 'ID'):
            obj.find_element_by_xpath(element_attribute_value).click()
            global result = True
    except:
        errorMessage = element_attribute_value
        global result = False
    else:
        print('element_attribute가 ID 또는 XPATH가 아닙니다.')
        global result = False
    finally:
        return result

def Search_And_SendKeys(obj, input_info, element_attribute, element_attribute_value):
	'''
	해당 화면에 Element(요소)를 검색하고 account_info로 받은 정보를 입력합니다. 설정한 시간내에 찾지못한 경우에는 결과값을 False로 반환하는 메소드입니다.
	account_info: 검색한 Element(요소)에 입력할 내용입니다.
	element_by: 검색할 Element의 속성입니다. (Resorce ID, XPATH, Class Name 등)
	element_path: 검색할 Element의 속성 값입니다.
	'''

	#메소드 실행전에 전역변수의 결과값을 초기화합니다.
	global result = None
	global errorMessage = None

    try:
        if (element_attribute == 'XPATH'):
            obj.find_element_by_xpath(element_attribute_value).send_keys(input_info)
            global result = True
        else (element_attribute == 'ID'):
            obj.find_element_by_xpath(element_attribute_value).send_keys(input_info)
            global result = True
    except:
        errorMessage = element_attribute_value
        global result = False
    else:
        print('element_attribute가 ID 또는 XPATH가 아닙니다.')
        global result = False
    finally:
        return result

def Assertion_Check(result_check):
	'''
	assertTrue(a): a가 True인지 테스트하고 실패시 메세지 출력합니다.
	반환된 결과 값을 비교하여 테스트 실행을 제어합니다.
	'''
	if assertTrue(result_check):
		pass
	else:
		print('확인 결과가 True가 아니므로 테스트를 중단합니다.')
		sys.exit()
		#pass #테스트용 코드입니다.

'''
[Test case part]
테스트 케이스는 unittest.TestCase 클래스를 상속받은뒤에 구현합니다.
클래스 단위로 테스트를 진행합니다.
class Testcase name():
	def setUp(): 테스트 케이스 메소드 실행 전에 실행됩니다.
	def tearDown(): 테스트 케이스 메소드 실행 후에 실행됩니다.
	def testcase(): 테스트 케이스 메소드입니다.
'''
class Kakao_sign_in(unittest.TestCase):
	def setUp(self):
        #초기화
        driver = self.driver

		#최초설치후 서버선택팝업화면에서 테스트 서버를 클릭합니다.
		Search_And_Click(driver, 'ID', 'android:id/text1')
		if (True != Assertion_Check(result)):
			print('해당 Element를 찾지못하였습니다. : ', errorMessage)

	def tearDown(self):
		print('Kakao_sign_in Test가 종료되었습니다.')

	def test_runs(self):
        driver.launch_app()
		Search_And_Click(driver, 'ID', 'com.packageName.android:id/more_button')
		if (True != Assertion_Check(result)):
			print('해당 Element를 찾지못하였습니다. : ', errorMessage)
        '''
		Search_To_Clickable(10, 'ID', 'com.packageName.android:id/kakao_login')
		if True != Assertion_Check(result):
			print('해당 Element를 찾지못하였습니다. : ', errorMessage)

		Search_To_Clickable(10, 'ID', 'com.packageName.android:id/tos_check_all')
		if True != Assertion_Check(result):
			print('해당 Element를 찾지못하였습니다. : ', errorMessage)

		Search_To_Clickable(10, 'ID', 'com.packageName.android:id/tos_progress_button')
		if True != Assertion_Check(result):
			print('해당 Element를 찾지못하였습니다. : ', errorMessage)

		driver.implicitly_wait(5)

		Search_SendKeys('deimwo@gmail.com', 10, XPATH, '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.webkit.WebView/android.webkit.WebView/android.view.View[1]/android.view.View[4]/android.view.View[1]/android.view.View[1]/android.widget.EditText')
		if True != Assertion_Check(result):
			print('해당 Element를 찾지못하였습니다. : ', errorMessage)

		Search_SendKeys('dkdkdkdk1234', 10, XPATH, '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.webkit.WebView/android.webkit.WebView/android.view.View[1]/android.view.View[4]/android.view.View[1]/android.view.View[3]/android.widget.EditText')
		if True != Assertion_Check(result):
			print('해당 Element를 찾지못하였습니다. : ', errorMessage)

		Search_To_Clickable(10, XPATH, '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.webkit.WebView/android.webkit.WebView/android.view.View[1]/android.view.View[4]/android.view.View[2]')
		if True != Assertion_Check(result):
			print('해당 Element를 찾지못하였습니다. : ', errorMessage)

		try:
			Search_To_Clickable(10, ID, 'agreeAll')
			Search_To_Clickable(10, ID, 'acceptButton')
		except:
			print('카카오 계정 로그인 도중 권한동의팝업이 미노출되었습니다.')
			pass

		driver.implicitly_wait(5)

		Search_To_Clickable(10, ID, 'com.packageName.android:id/birthday')
		if True != Assertion_Check(result):
			print('해당 Element를 찾지못하였습니다. : ', errorMessage)

		Search_To_Clickable(10, XPATH, '/hierarchy/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.ScrollView/android.widget.LinearLayout/android.widget.Button[2]')
		if True != Assertion_Check(result):
			print('해당 Element를 찾지못하였습니다. : ', errorMessage)

		driver.implicitly_wait(5)

		Search_To_Clickable(10, XPATH, '/hierarchy/android.widget.FrameLayout/android.widget.LinearLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.FrameLayout/android.widget.RelativeLayout/android.widget.LinearLayout/android.widget.Button')
		if True != Assertion_Check(result):
			print('해당 Element를 찾지못하였습니다. : ', errorMessage)

		#driver.find_element_by_id('com.packageName.android:id/signUpButton').click()
		#signUpButton = wait.until(EC.element_to_be_clickable((By.ID, 'id/signUpButton')))
		#signUpButton.click()
		'''
'''
class Onboarding(unittest.TestCase):
	def setUp(self):
		print('Onboarding Test Start')
		accept_ok = wait.until(EC.element_to_be_clickable((By.ID, 'com.packageName.android:id/tv_ok')))
		accept_ok.click()

	def tearDown(self):
		print('Onboarding Test done')

	def test_runs(self):
		skipButton = wait.until(EC.element_to_be_clickable((By.ID, 'com.packageName.android:id/skip_button')))
		skipButton.click()

		nextButton = wait.until(EC.element_to_be_clickable((By.ID, 'com.packageName.android:id/nextButton')))
		nextButton.click()
		nextButton.click()
		nextButton.click()
		startButton = wait.until(EC.element_to_be_clickable((By.ID, 'com.packageName.android:id/closeButton')))
		startButton.click()
'''
'''
class KaKao_sign_out(unittest.TestCase):
	def setUp(self):
		permissionKr_ok = wait.until(EC.element_to_be_clickable((By.ID, 'com.packageName.android:id/tv_ok')))
		permissionKr_ok.click()

	def tearDown(self):
		print('Kakao sign out: PASS')

	def test_runs(slef):
		iconView = wait.until(EC.element_to_be_clickable((By.ID, 'com.packageName.android:id/iconView')))
		iconView.click()

		moreButton = wait.until(EC.element_to_be_clickable((By.ID, 'com.packageName.android:id/appBarSettingsButton')))
		moreButton.click()
'''

'''
모든 테스트 케이스를 실행하는 코드
if __name__ == '__main__':
	unittest.main()

특정 테스트 케이스만 실행하는 코드
if __name__ == '__main__':
    runner = unittest.TextTestRunner()
    runner.run(unittest.makeSuite(CustomTests, 'test'))
'''
if __name__ == '__main__':
	unittest.main()

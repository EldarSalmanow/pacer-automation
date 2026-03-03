import time
import uiautomator2 as uia2

from emulator import Emulator
from route import Route


class Pacer:
    emulator: Emulator
    # device: uia2.UIAutomatorServer

    def __init__(self, 
                 emulator: Emulator,
                 device):
        self.emulator = emulator
        self.device = device


    def login(self, 
              email: str, 
              password: str):
        time.sleep(3)

        agree_btn = self.device(textContains="Agree")

        if agree_btn.exists():
            agree_btn.click()

            time.sleep(3)

        login_btn = self.device(textContains="Log In", className="android.widget.Button")
        
        if login_btn.exists():
            login_btn.click()
            
            time.sleep(5)

        login_via_email_btn = self.device(resourceId="cc.pacer.androidapp:id/rl_login_with_email")
        
        if login_via_email_btn.exists():
            login_via_email_btn.click()
            
            time.sleep(5)

            email_field = self.device(textContains="Email", className="android.widget.EditText")
            email_field.set_text(email)

            time.sleep(3)

            password_field = self.device(textContains="Password", className="android.widget.EditText")
            password_field.set_text(password)

            time.sleep(3)

            self.device.press('back')

            time.sleep(3)

            login_btn_apply = self.device(clickable=True, className="android.widget.RelativeLayout")
            login_btn_apply.click()

            time.sleep(60)

        google_play_cancel_btn = self.device(text="CANCEL", className="android.widget.TextView")
    
        if google_play_cancel_btn.exists():
            google_play_cancel_btn.click()
        
            time.sleep(3)

        skip_pro_version_btn = self.device(textContains="Skip", className="android.widget.TextView")
    
        if skip_pro_version_btn.exists():
            skip_pro_version_btn.click()
        
            time.sleep(30)

        update_settings_btn = self.device(textContains="UPDATE SETTINGS", className="android.widget.TextView")
        
        if update_settings_btn.exists():
            update_settings_btn.click()

            time.sleep(3)

        allow_update_settings_btn = self.device(textContains="Allow", className="android.widget.Button")

        if allow_update_settings_btn.exists():
            allow_update_settings_btn.click()

            time.sleep(3)

        close_whats_new_btn = self.device(textContains="Close", className="android.widget.TextView")

        if close_whats_new_btn.exists():
            close_whats_new_btn.click()

            time.sleep(3)


    def start_route(self, 
                    route: Route,
                    interval_seconds: float, 
                    speed_kmh: float):
        time.sleep(2)

        gps_btn = self.device(textContains="GPS", className="android.widget.TextView")
        gps_btn.click()

        time.sleep(3)

        turn_on_btn = self.device(textContains="Turn")

        if turn_on_btn.exists():
            turn_on_btn.click()

            time.sleep(3)

        run_btn = self.device(textContains="Run", className="android.widget.TextView")
        run_btn.click()

        time.sleep(3)

        turn_on_btn = self.device(textContains="Turn")

        if turn_on_btn.exists():
            turn_on_btn.click()

            time.sleep(3)

        start_btn = self.device(resourceId="cc.pacer.androidapp:id/rl_btn_record")
        start_btn.click()

        time.sleep(20)

        print(f"Начинаем движение по маршруту из {len(route.points)} точек, скорость: {speed_kmh} км/ч")

        for lat, lon in route.interpolate(interval_seconds, speed_kmh):
            self.emulator.emu_geo_fix(lon, lat)

            time.sleep(interval_seconds)

        time.sleep(3)

        finish_btn_1 = self.device(resourceId="cc.pacer.androidapp:id/btn_finish")
        finish_btn_1.click()

        time.sleep(3)

        finish_btn_2 = self.device(resourceId="cc.pacer.androidapp:id/btn_finish")
        finish_btn_2.click()

        time.sleep(3)

        save_btn = self.device(textContains="Save Activity", clickable=True)
        save_btn.click()

        time.sleep(3)

        return_btn_1 = self.device(resourceId="cc.pacer.androidapp:id/toolbar_return_button")
        return_btn_1.click()

        time.sleep(3)

        return_btn_2 = self.device(resourceId="cc.pacer.androidapp:id/toolbar_return_button")
        return_btn_2.click()


    @staticmethod
    def open(emulator: Emulator) -> 'Pacer':
        emulator.shell(f"am start -n cc.pacer.androidapp/.ui.splash.SplashActivity")

        ui_device = uia2.connect(emulator.serial())

        pacer = Pacer(emulator, ui_device)

        time.sleep(20)

        return pacer

import yaml


class Config:
    data: dict

    def __init__(self, 
                 path: str):
        with open(path, 'r', encoding='utf-8') as f:
            data = yaml.load(f, Loader=yaml.SafeLoader)

        self.data = data

    def host(self):
        return self.data['emulator']['host']

    def port(self):
        return self.data['emulator']['port']

    def apk_url(self):
        return self.data['pacer']['apk_url']

    def email(self):
        return self.data['pacer']['email']

    def password(self):
        return self.data['pacer']['password']

    def duration(self):
        return self.data['run']['duration']

    def speed_kmh(self):
        return self.data['run']['speed_kmh']

    def gps_interval_sec(self):
        return self.data['run']['gps_interval_sec']

    def target_length_km(self):
        return self.data['routes']['target_length_km']

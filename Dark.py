import ctypes
import winreg
key_path = r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize"
access = winreg.KEY_READ | winreg.KEY_SET_VALUE
with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key_path, 0, access) as key:
    current_theme, _ = winreg.QueryValueEx(key, "AppsUseLightTheme")
    new_theme = 0 if current_theme == 1 else 1
    winreg.SetValueEx(key, "AppsUseLightTheme", 0, winreg.REG_DWORD, new_theme)
    winreg.SetValueEx(key, "SystemUsesLightTheme", 0, winreg.REG_DWORD, new_theme)
ctypes.windll.user32.SendMessageTimeoutW(
    0xFFFF, 0x001A, 0, "ImmersiveColorSet", 0x0002, 5000, None
)

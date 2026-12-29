; Pemasang Arunika untuk Windows 10/11 64-bit. Terpasang untuk pengguna ini saja, tanpa hak administrator.
Unicode true
SetCompressor /SOLID lzma
SetCompressorDictSize 64
!include MUI2.nsh
!include x64.nsh
!include WinVer.nsh
!include LogicLib.nsh
!addplugindir /x86-unicode "build/plugin"
!define NAMA "Arunika"
!define VERSI "1.0.0"
!define AUMID "id.arunika.laptop"
!define KUNCI "Software\Microsoft\Windows\CurrentVersion\Uninstall\Arunika"
Name "${NAMA}"
OutFile "dist/Arunika-Pemasang-${VERSI}.exe"
RequestExecutionLevel user
InstallDir "$LOCALAPPDATA\Programs\Arunika"
BrandingText "${NAMA} ${VERSI}"
VIProductVersion "${VERSI}.0"
VIAddVersionKey /LANG=0 "ProductName" "${NAMA}"
VIAddVersionKey /LANG=0 "FileDescription" "Pemasang ${NAMA}"
VIAddVersionKey /LANG=0 "FileVersion" "${VERSI}"
VIAddVersionKey /LANG=0 "ProductVersion" "${VERSI}"
VIAddVersionKey /LANG=0 "LegalCopyright" "${NAMA}"
!define MUI_ICON "build/icon.ico"
!define MUI_UNICON "build/icon.ico"
!define MUI_ABORTWARNING
!define MUI_FINISHPAGE_RUN "$INSTDIR\Arunika.exe"
!insertmacro MUI_PAGE_WELCOME
!insertmacro MUI_PAGE_COMPONENTS
!insertmacro MUI_PAGE_INSTFILES
!insertmacro MUI_PAGE_FINISH
!insertmacro MUI_UNPAGE_CONFIRM
!insertmacro MUI_UNPAGE_INSTFILES
!insertmacro MUI_LANGUAGE "Indonesian"

!macro TUTUP
  ; tutup aplikasi yang masih terbuka supaya berkasnya bisa diganti
  nsExec::Exec '"$SYSDIR\taskkill.exe" /IM "Arunika.exe" /T'
  Pop $0
  Sleep 1200
  nsExec::Exec '"$SYSDIR\taskkill.exe" /F /IM "Arunika.exe" /T'
  Pop $0
  Sleep 300
!macroend
!macro HAPUSBERKAS
  ; hanya folder tetap milik aplikasi, tidak pernah folder pilihan pengguna
  RMDir /r "$LOCALAPPDATA\Programs\Arunika"
!macroend

Function .onInit
  ${IfNot} ${RunningX64}
    MessageBox MB_ICONSTOP "Arunika membutuhkan Windows 64-bit."
    Abort
  ${EndIf}
  ${IfNot} ${AtLeastWin10}
    MessageBox MB_ICONSTOP "Arunika membutuhkan Windows 10 atau yang lebih baru."
    Abort
  ${EndIf}
  StrCpy $INSTDIR "$LOCALAPPDATA\Programs\Arunika"
FunctionEnd

Section "Arunika (wajib)" SUtama
  SectionIn RO
  SetShellVarContext current
  !insertmacro TUTUP
  !insertmacro HAPUSBERKAS
  SetOutPath "$INSTDIR"
  File /r /x dxcompiler.dll /x dxil.dll "dist/win-unpacked/*.*"
  WriteUninstaller "$INSTDIR\Hapus Arunika.exe"
  CreateShortCut "$SMPROGRAMS\Arunika.lnk" "$INSTDIR\Arunika.exe" "" "$INSTDIR\Arunika.exe" 0
  WinShell::SetLnkAUMI "$SMPROGRAMS\Arunika.lnk" "${AUMID}"
  WriteRegStr HKCU "${KUNCI}" "DisplayName" "${NAMA}"
  WriteRegStr HKCU "${KUNCI}" "DisplayVersion" "${VERSI}"
  WriteRegStr HKCU "${KUNCI}" "Publisher" "${NAMA}"
  WriteRegStr HKCU "${KUNCI}" "DisplayIcon" "$INSTDIR\Arunika.exe,0"
  WriteRegStr HKCU "${KUNCI}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${KUNCI}" "UninstallString" '"$INSTDIR\Hapus Arunika.exe"'
  WriteRegStr HKCU "${KUNCI}" "QuietUninstallString" '"$INSTDIR\Hapus Arunika.exe" /S'
  WriteRegDWORD HKCU "${KUNCI}" "NoModify" 1
  WriteRegDWORD HKCU "${KUNCI}" "NoRepair" 1
  SectionGetSize ${SUtama} $0
  WriteRegDWORD HKCU "${KUNCI}" "EstimatedSize" $0
SectionEnd

Section "Pintasan di Desktop"
  CreateShortCut "$DESKTOP\Arunika.lnk" "$INSTDIR\Arunika.exe" "" "$INSTDIR\Arunika.exe" 0
  WinShell::SetLnkAUMI "$DESKTOP\Arunika.lnk" "${AUMID}"
SectionEnd

Section "un.Arunika"
  SetShellVarContext current
  !insertmacro TUTUP
  ; data pengguna di $APPDATA\Arunika sengaja dibiarkan
  Delete "$SMPROGRAMS\Arunika.lnk"
  Delete "$DESKTOP\Arunika.lnk"
  DeleteRegKey HKCU "${KUNCI}"
  SetOutPath "$TEMP"
  !insertmacro HAPUSBERKAS
SectionEnd

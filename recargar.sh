#!/bin/zsh
# Recarga la pestaña de Chrome que ya tiene el preview; abre una sólo si no hay ninguna.
URL="http://127.0.0.1:4176/diseno/preview.html"
osascript <<OSA
tell application "Google Chrome"
  set hecho to false
  repeat with w in windows
    repeat with t in tabs of w
      if URL of t starts with "$URL" then
        reload t
        set hecho to true
      end if
    end repeat
  end repeat
  if not hecho then open location "$URL"
  activate
end tell
OSA

function main.play_movie(doc)
    -- Style the background to match.
    ele = doc:QuerySelector("background")
    if ele ~= nil then
        ele:SetAttribute("style", "decorator: image(menu_bg_main scale-none);")
    end
end

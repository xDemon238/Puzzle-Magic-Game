def cut_image(main_bg, width, height):
    left = (main_bg.width - width) / 2
    top = (main_bg.height - height) / 2
    right = (main_bg.width + width) / 2
    bottom = (main_bg.height + height) / 2

    left = max(0, left)
    top = max(0, top)
    right = min(main_bg.width, right)
    bottom = min(main_bg.height, bottom)

    main_bg = main_bg.crop((left, top, right, bottom))
    return main_bg

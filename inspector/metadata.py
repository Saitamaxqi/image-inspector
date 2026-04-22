from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS


def extract_metadata(image_path):
    # open the image
    image = Image.open(image_path)
    lines = []

    # extracting the exif metadata
    exifdata = image.getexif()

    # looping through all the tags present in exifdata
    for tagid in exifdata:

        # getting the tag name instead of tag id
        tagname = TAGS.get(tagid, tagid)

        # passing the tagid to get its respective value
        value = exifdata.get(tagid)

        lines.append(f"{tagname:25}: {value}")

    # extracting GPS info if available
    gps_info = exifdata.get_ifd(0x8825)
    if gps_info:
        lines.append("\n--- GPS Coordinates ---")
        lat = gps_info.get(2)
        lat_ref = gps_info.get(1)
        lon = gps_info.get(4)
        lon_ref = gps_info.get(3)

        if lat and lat_ref and lon and lon_ref:
            lat_str = f"{float(lat[0])}°{float(lat[1])}'{float(lat[2]):.2f}\"{lat_ref}"
            lon_str = f"{float(lon[0])}°{float(lon[1])}'{float(lon[2]):.2f}\"{lon_ref}"
            lines.append(f"{'Latitude':25}: {lat_str}")
            lines.append(f"{'Longitude':25}: {lon_str}")

    return "\n".join(lines)
from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS


# def _get_exif_data(image_path):
#     try:
#         image = Image.open(image_path)
#         exif = image._getexif()

#         if not exif:
#             return {}

#         exif_data = {}
#         for tag_id, value in exif.items():
#             tag_name = TAGS.get(tag_id, tag_id)

#             if tag_name == "GPSInfo":
#                 gps_data = {}
#                 for gps_tag_id, gps_value in value.items():
#                     gps_tag_name = GPSTAGS.get(gps_tag_id, gps_tag_id)
#                     gps_data[gps_tag_name] = gps_value
#                 exif_data[tag_name] = gps_data
#             else:
#                 exif_data[tag_name] = value

#         return exif_data

#     except Exception as e:
#         return {"Error": str(e)}


# def _convert_to_degrees(value):
#     try:
#         d = value[0][0] / value[0][1]
#         m = value[1][0] / value[1][1]
#         s = value[2][0] / value[2][1]
#         return d + (m / 60.0) + (s / 3600.0)
#     except Exception:
#         return None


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

    return "\n".join(lines)
import zlib
import struct
import os

os.makedirs("images/uploads", exist_ok=True)

def create_png(width, height, color_bg, color_accent, text_label, filename):
    # Uncompressed raw scanlines: each row starts with 0 (no filter)
    # Generate an architectural pattern grid image
    raw_data = bytearray()
    
    r_bg, g_bg, b_bg = color_bg
    r_ac, g_ac, b_ac = color_accent
    
    for y in range(height):
        raw_data.append(0)  # Filter type 0
        for x in range(width):
            # Draw architectural grid and diagonal rebar pattern
            is_grid = (x % 40 == 0) or (y % 40 == 0)
            is_border = (x < 8 or x > width - 9 or y < 8 or y > height - 9)
            is_diagonal = ((x + y) % 60 < 3) and (x > 100 and x < 700 and y > 80 and y < 520)
            is_center_block = (x > 200 and x < 600 and y > 150 and y < 450)
            
            if is_border:
                raw_data.extend([r_ac, g_ac, b_ac])
            elif is_diagonal:
                raw_data.extend([min(255, r_ac + 40), min(255, g_ac + 40), min(255, b_ac + 40)])
            elif is_grid:
                raw_data.extend([min(255, r_bg + 40), min(255, g_bg + 40), min(255, b_bg + 40)])
            elif is_center_block and ((x % 80 < 60) and (y % 60 < 45)):
                raw_data.extend([min(255, r_bg + 25), min(255, g_bg + 25), min(255, b_bg + 30)])
            else:
                raw_data.extend([r_bg, g_bg, b_bg])
                
    # Compress scanlines with zlib
    compressed = zlib.compress(raw_data, 9)
    
    # PNG Header
    png = bytearray(b'\x89PNG\r\n\x1a\n')
    
    # IHDR Chunk
    ihdr_data = struct.pack('>IIBBBBB', width, height, 8, 2, 0, 0, 0)
    ihdr_crc = zlib.crc32(b'IHDR' + ihdr_data)
    png.extend(struct.pack('>I', 13))
    png.extend(b'IHDR')
    png.extend(ihdr_data)
    png.extend(struct.pack('>I', ihdr_crc))
    
    # IDAT Chunk
    idat_crc = zlib.crc32(b'IDAT' + compressed)
    png.extend(struct.pack('>I', len(compressed)))
    png.extend(b'IDAT')
    png.extend(compressed)
    png.extend(struct.pack('>I', idat_crc))
    
    # IEND Chunk
    iend_crc = zlib.crc32(b'IEND')
    png.extend(struct.pack('>I', 0))
    png.extend(b'IEND')
    png.extend(struct.pack('>I', iend_crc))
    
    with open(filename, 'wb') as f:
        f.write(png)
    print(f"Wrote {filename} ({width}x{height}, {len(png)} bytes)")

# Generate 4 distinct architectural concrete project images
create_png(800, 600, (20, 24, 30), (217, 119, 6), "HERO", "images/uploads/hero-featured.jpg")
create_png(800, 600, (24, 28, 36), (245, 158, 11), "TOWERS", "images/uploads/khyber-towers.jpg")
create_png(800, 600, (18, 22, 28), (59, 130, 246), "PLAZA", "images/uploads/commercial-plaza.jpg")
create_png(800, 600, (22, 26, 32), (16, 185, 129), "FLYOVER", "images/uploads/bypass-flyover.jpg")

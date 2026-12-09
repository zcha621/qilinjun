"""Create public media derivatives; never modify the private source files.
Usage: python tools/prepare_media.py SOURCE_DIRECTORY
Requires Pillow and PyMuPDF. Degree certificates are intentionally excluded.
"""
from pathlib import Path
import argparse, io
import pymupdf as fitz
from PIL import Image, ImageOps, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / 'images' / 'gallery'
DOCS = ROOT / 'documents'
for path in (IMAGES, DOCS): path.mkdir(parents=True, exist_ok=True)
parser = argparse.ArgumentParser()
parser.add_argument('source', type=Path)
source = parser.parse_args().source
manifest = []

def web_images(image, slug, maxsize=(2000, 1800)):
    image = image.convert('RGB')
    image.thumbnail(maxsize, Image.Resampling.LANCZOS)
    image.save(IMAGES / f'{slug}.webp', 'WEBP', quality=90, method=6)
    small = image.copy()
    small.thumbnail((800, 640), Image.Resampling.LANCZOS)
    small.save(IMAGES / f'{slug}-thumb.webp', 'WEBP', quality=86, method=6)
    manifest.append((slug, image.size, (IMAGES/f'{slug}.webp').stat().st_size))

def public_pdf(images, slug, redacted=False):
    doc = fitz.open()
    note = ('Public display copy - personal identifiers redacted.' if redacted
            else 'Public display copy - cropped and oriented from the supplied original.')
    for image in images:
        image = image.convert('RGB')
        image.thumbnail((2200, 2200), Image.Resampling.LANCZOS)
        width = 750 if image.width > image.height else 540
        height = width * image.height / image.width
        page = doc.new_page(width=width+40, height=height+65)
        stream = io.BytesIO()
        image.save(stream, format='JPEG', quality=94)
        page.insert_image(fitz.Rect(20, 20, width+20, height+20), stream=stream.getvalue())
        page.insert_text((20,height+44), note, fontsize=9, color=(.25,.25,.25))
    doc.set_metadata({'title':slug.replace('-',' ').title(), 'author':'Linjun Qi',
                      'subject':'Public display copy; private source documents are not included.'})
    doc.save(DOCS/f'{slug}.pdf', garbage=4, deflate=True, clean=True)
    doc.close()

def scan(filename, page_number, crop, masks=(), rotation=0):
    """Coordinates refer to the reviewed 1.5x rendering after page rotation.
    Only a new flattened raster goes into the public PDF: no source objects,
    OCR layers, annotations, embedded files or original metadata are copied.
    """
    with fitz.open(source/'qlj证件扫描'/filename) as doc:
        page=doc[page_number]
        page.set_rotation(rotation)
        pix=page.get_pixmap(matrix=fitz.Matrix(3,3), alpha=False)
        im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    draw=ImageDraw.Draw(im)
    for rect in masks:
        draw.rectangle(tuple(round(x*2) for x in rect), fill='#282d2a')
    return im.crop(tuple(round(x*2) for x in crop))

# Photos: preserve faces and signage; crop only distracting outer areas.
for filename,slug,crop in [
 ('成都5月.jpg','chengdu-may-2025',None),
 ('成都7月.jpg','chengdu-july-2025',None),
 ('遂宁.jpg','suining-2025',(40,180,9030,4450))]:
    im=ImageOps.exif_transpose(Image.open(source/filename)).convert('RGB')
    if crop: im=im.crop(crop)
    web_images(im,slug,(2200,1500))

im=ImageOps.exif_transpose(Image.open(source/'锦旗.jpg')).convert('RGB')
# Irreversible opaque removal of the pennant donor's identifying inscription.
ImageDraw.Draw(im).rectangle((450,985,507,1285),fill='#282d2a')
im=im.crop((290,530,820,1425))
web_images(im,'clinical-appreciation',(1000,1500))

# Four-corner perspective correction, followed by 90-degree orientation.
im=ImageOps.exif_transpose(Image.open(source/'学习证书.jpg')).convert('RGB')
im=im.transform((990,1400),Image.Transform.QUAD,
                (60,372,32,1732,995,1668,1004,458),Image.Resampling.BICUBIC)
im=im.rotate(90,expand=True)
web_images(im.copy(),'classical-formulas-training')
public_pdf([im],'classical-formulas-training')

specs=[
 ('graduate-honor','优秀毕业生.pdf',[(0,(12,14,1063,751),[],0)],0),
 ('cancer-pain-award','周周见荣誉证书.pdf',[(0,(10,80,1423,1085),[],270)],0),
 ('medical-qualification','医师资格证.pdf',[
  (0,(115,76,888,626),[],0),
  (1,(70,97,848,622),[(188,457,449,545),(257,297,350,317),(739,126,819,196)],0)],1),
 ('medical-registration','医师执业证书.pdf',[
  (0,(78,77,852,623),[],0),
  (1,(124,120,886,626),[(250,464,467,563),(640,183,853,235)],0)],1),
 ('cet6','六级证书.pdf',[
  (0,(135,113,618,874),[(220,451,414,524),(235,699,407,742),(488,480,593,511)],0)],0),
 ('cet4','四级证书.pdf',[
  (0,(9,72,585,886),[(143,476,315,510),(143,519,329,555),(194,767,363,805),(473,540,544,559)],90)],0)
]
for slug,filename,pages,cover in specs:
    images=[scan(filename,*params) for params in pages]
    web_images(images[cover].copy(),slug)
    public_pdf(images,slug,any(bool(p[2]) for p in pages))

# Efficient portrait derivative, keeping the supplied photograph unchanged.
im=ImageOps.exif_transpose(Image.open(source/'入职照片.jpg')).convert('RGB')
im.thumbnail((720,1061),Image.Resampling.LANCZOS)
im.save(ROOT/'images'/'portrait.webp','WEBP',quality=90,method=6)
for row in manifest: print(*row)
print('Prepared',len(manifest),'public gallery images and',len(list(DOCS.glob('*.pdf'))),'PDFs.')

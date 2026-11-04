async function compressImage(file) {
    const image = await createImageBitmap(file);
    const canvas = document.createElement('canvas');

    const scale = Math.min(512 / image.width, 512 / image.height, 1);

    canvas.width = image.width * scale;
    canvas.height = image.height * scale;

    canvas.getContext('2d').drawImage(image, 0, 0, canvas.width, canvas.height);

    return new Promise(resolve => {
        canvas.toBlob(blob => {
            resolve(new File([blob], 'compressed.jpg', { type: 'image/jpeg' }));
        }, 'image/jpeg', 0.8);
    });
}

export default compressImage;
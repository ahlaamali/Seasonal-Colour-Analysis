
import { useState } from 'react';

function ImageUpload() {
    const [photo, setPhoto] = useState(null);
    const [imageFile, setImageFile] = useState(null); //iamgeFie is the actual selected file that will be sent to FastAPI.
    const [error, setError] = useState('');

    function handlePhotoChange(event) {
        const file = event.target.files[0];
        if (!file) return;

        if (!file.type.startsWith('image/')) {
            setError('Please choose an image file.');
            return;
        }

    async function handleUpload(file) {
        const formData = new FormData();
        formData.append('file', file);

        const response = await fetch('http://127.0.0.1:8000/upload', {
            method: 'POST',
            body: formData,
        });

        const data = await response.json();
        console.log(data);
    }
        

        setPhoto(URL.createObjectURL(file));
        setImageFile(file);
        setError('');
        handleUpload(file);
    }


    return (
        <section className="image-upload">
            <div className="photo-container">
                {photo ? (
                    <img
                        src={photo}
                        alt="Your garment"
                        className="photo-preview"
                        
                    />
                ) : (
                    <p>Photo preview</p>
                )}
            </div>

            <div className="upload-options">
                <label
                    htmlFor="choose-photo"
                    className="upload-button"
                >
                    Upload a photo
                </label>

                <input
                    id="choose-photo"
                    type="file"
                    accept="image/*"
                    onChange={handlePhotoChange}
                    className="file-input"
                />

      
            </div>

            {error && <p role="alert">{error}</p>}
        </section>
    );
}

export default ImageUpload;

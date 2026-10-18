
import { useState } from 'react';

function ImageUpload() {
    const [photo, setPhoto] = useState(null);
    const [error, setError] = useState('');

    function handlePhotoChange(event) {
        const file = event.target.files[0];

        if (!file) return;

        if (!file.type.startsWith('image/')) {
            setError('Please choose an image file.');
            return;
        }

        setPhoto(URL.createObjectURL(file));
        setError('');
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

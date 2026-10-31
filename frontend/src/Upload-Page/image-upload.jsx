
import { useState, useEffect } from 'react';

function ImageUpload({season}) {
    const [photo, setPhoto] = useState(null);
    const [imageFile, setImageFile] = useState(null);
    const [error, setError] = useState('');
    const [result, setResult] = useState(null);
    const [status, setStatus] = useState("idle");

    useEffect(() => {
    return () => {
        if (photo) {
            URL.revokeObjectURL(photo);
        }
    };
}, [photo]);

    async function handleUpload(file) {
        setStatus("loading");
        const formData = new FormData();
        formData.append('file', file);
        formData.append('season', season);

        try {
            const response = await fetch('http://127.0.0.1:8000/upload', {
            method: 'POST',
            body: formData,
            });

            if (!response.ok) {
            throw new Error('Please try again.');
            }

            const data = await response.json();
            console.log("Backend response:", data);
            setResult(data.result ?? data);
            setError('');
            setStatus("success"); 

        } catch (err) {
            console.error('Upload error:', err);
            setError(err.message || 'Upload failed. Please try again.');  
          }
        
        }

    function handlePhotoChange(event) {
        const file = event.target.files[0];
        if (!file) return;
        if (!file.type.startsWith('image/')) {
            setError('Please choose an image file.');
            setStatus("error");
            return;
        }
      

        setPhoto(URL.createObjectURL(file));
        setResult(null);
        setImageFile(file);
        setError('');
        handleUpload(file);
    }
    
    console.log("Selected season:", season);
    console.log("Result data:", result);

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

      
           {error && <p role="alert">{error}</p>}
           </div>

        {result && (
        <div className="analysis-result">
            <h2>Your Colour Analysis</h2>

            <p>
            {result.match >= 50
                ? `This colour matches your ${season} season!`
                : `This colour is a weaker match for your ${season} season.`}
            </p>

            <p>Match percentage: {result?.match ?? "No score yet"}%</p>
        </div>
        )}
        
        </section>
        
    );
}

export default ImageUpload;

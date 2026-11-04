
import { useState, useEffect } from 'react';

function ImageUpload({season,subSeason}) {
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
        formData.append('subSeason', subSeason);

        try {
            const response = await fetch('https://yajuvfg7k0.execute-api.ca-central-1.amazonaws.com/upload', {
            method: 'POST',
            body: formData,
            });

            if (!response.ok) {
                const errorData = await response.json();
                console.log("Backend validation error:", errorData);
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
            setStatus("error");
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
                    <p>Image</p>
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
           {status === "loading" && (
            <p className="analyzing">
                Analyzing...
            </p>
         )}
           </div>

        {result && (
        <div className="analysis-fade-in">
            <h2>Your Colour Analysis</h2>

            {result.match >= 60 ? (
            <>
                <p>This is in line with {subSeason}!</p>

            </>
        ) : (
            <p>This is not in line with {subSeason}.</p>
        )}

        <p>Match percentage: {Number(result.match).toFixed(0)}%</p>
        </div>
        )}
        
        </section>
        
    );
}

export default ImageUpload;

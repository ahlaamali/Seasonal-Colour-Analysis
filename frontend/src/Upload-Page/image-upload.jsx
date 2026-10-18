import { useEffect, useRef, useState } from 'react';

function ImageUpload() {
    const [photo, setPhoto] = useState(null);
    const [cameraOpen, setCameraOpen] = useState(false);
    const [error, setError] = useState('');
    const videoRef = useRef(null);
    const streamRef = useRef(null);

    const stopCamera = () => {
        streamRef.current?.getTracks().forEach(t => t.stop());
        streamRef.current = null;
        setCameraOpen(false);
    };

    const handlePhotoChange = (e) => {
        const file = e.target.files[0];
        if (!file) return;
        stopCamera();
        setPhoto(URL.createObjectURL(file));
        setError('');
    };

    const startCamera = async () => {
        setError('');
        try {
            streamRef.current = await navigator.mediaDevices.getUserMedia({
                video: { facingMode: 'environment' }, audio: false
            });
            setCameraOpen(true);
        } catch {
            setError('Could not open camera. Please allow camera access or upload a photo.');
        }
    };

    useEffect(() => {
        if (cameraOpen && videoRef.current) {
            videoRef.current.srcObject = streamRef.current;
        }
    }, [cameraOpen]);

    useEffect(() => () => stopCamera(), []);

    const takePhoto = () => {
        const video = videoRef.current;
        if (!video?.videoWidth) return setError('Please wait for the camera to start.');
        const canvas = document.createElement('canvas');
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        canvas.getContext('2d').drawImage(video, 0, 0);
        setPhoto(canvas.toDataURL('image/jpeg'));
        stopCamera();
        setError('');
    };

    const startAgain = () => { stopCamera(); setPhoto(null); setError(''); };

    return (
        <section className="image-upload">
            <div className="photo-container">
                {photo      ? <img src={photo} alt="Your garment" className="photo-preview" />
                : cameraOpen ? <video ref={videoRef} autoPlay playsInline className="camera-preview" />
                :              <p>Your photo will appear here</p>}
            </div>

            <div className="upload-options">
                <label htmlFor="choose-photo" className="upload-button">Upload a file</label>
                <input id="choose-photo" type="file" accept="image/*"
                       onChange={handlePhotoChange} className="file-input" />

                <button type="button" onClick={cameraOpen ? takePhoto : startCamera}>
                    {cameraOpen ? 'Capture photo' : 'Take a picture'}
                </button>

                {(photo || cameraOpen) &&
                    <button type="button" onClick={startAgain}>Start again</button>}
            </div>

            {error && <p role="alert">{error}</p>}
        </section>
    );
}

export default ImageUpload;

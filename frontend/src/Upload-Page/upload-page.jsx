import ImageUpload from './image-upload';
import './upload.css'
import '../Footer/footer.css';
import '../Header/header.css';
import BackButton from './Back-button';


function Upload({onBack, season}) {
  return(
    <>
     <ImageUpload season={season} />
     <BackButton onBack={onBack} />

    </>

  );
}

export default Upload;
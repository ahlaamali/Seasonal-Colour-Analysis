import ImageUpload from './image-upload';
import './upload.css'
import '../Footer/footer.css';
import '../Header/header.css';
import BackButton from './Back-button';


function Upload({onBack}) {
  return(
    <>
     <ImageUpload/>    
     <BackButton onBack={onBack} />

    </>

  );
}

export default Upload;
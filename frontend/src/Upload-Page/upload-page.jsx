import ImageUpload from './image-upload';
import './upload.css'
import '../Footer/footer.css';
import '../Header/header.css';
import BackButton from './Back-button';


function Upload({onBack, season,subSeason}) {
  return(
    <>
     <ImageUpload 
     season={season}
     subSeason={subSeason} />
     <BackButton onBack={onBack} />

    </>

  );
}

export default Upload;
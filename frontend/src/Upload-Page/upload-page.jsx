import Footer from '../Footer/footer';
import Header from '../Header/header';
import ImageUpload from './image-upload';
import './upload.css'
import '../Footer/footer.css';
import '../Header/header.css';


function Upload() {
  return(
    <>
     <Header title="Upload your photo"/>
     <ImageUpload/> 
     <Footer />
    </>

  );
}

export default Upload;
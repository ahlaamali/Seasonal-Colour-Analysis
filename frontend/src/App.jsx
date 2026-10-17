import './App.css';
import './Header/header.css';
import Header from './Header/header';
import Selector from './Season-Selector/selector';
import './Season-Selector/selector.css';
import Footer from './Footer/footer';

import './Footer/footer.css';


function App() {
  return (
    <div className="landingPage">
        <Header/>
      <main className ="seasonContent">
        <Selector />
      </main>
      <Footer />
    </div>
  );
}

export default App;

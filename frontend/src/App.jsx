import {BrowserRouter as Router, Routes, Route} from 'react-router-dom'
import 'leaflet/dist/leaflet.css'
import Header from './components/ui/Header'
import Footer from './components/ui/Footer'
import Home from './components/Home'
import BlogHome from './components/blog/BlogHome'
import CategoryDetail from './components/blog/CategoryDetail'
import PostDetail from './components/blog/PostDetail'
import BoroughList from './components/BoroughList'
import BoroughDetail from './components/BoroughDetail'
import LibraryList from './components/LibraryList'
import LibraryDetail from './components/LibraryDetail'
import ParkList from './components/ParkList'
import ParkDetail from './components/ParkDetail'
import PageNotFound from './components/ui/PageNotFound'

function App() {

  return (
      <Router>
        <Header/>
        <section className='flex-grow px-3'>
          <Routes>
              <Route path="/" element={<Home />} />
              <Route path="/blog" element={<BlogHome/>} />
              {/* <Route path="/boroughs" element={<BoroughList />} /> */}
              {/* <Route path="/parks" element={<ParkList />} /> */}
              <Route path="/libraries" element={<LibraryList />} />
              <Route path="/boroughs/:boroughLink" element={<BoroughDetail />} />
              <Route path="/parks/:parkLink" element={<ParkDetail />} />
              <Route path="/libraries/:libraryLink" element={<LibraryDetail />} />
              <Route path="/blog/:categoryLink" element={<CategoryDetail />} />
              <Route path="/blog/:categoryLink/:postLink" element={<PostDetail />} />
              <Route path="*" element={<PageNotFound />} />
            </Routes>
        </section>
        <Footer/>
      </Router>
  )
}

export default App

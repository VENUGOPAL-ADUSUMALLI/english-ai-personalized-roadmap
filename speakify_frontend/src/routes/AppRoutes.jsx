import { Route, Routes } from 'react-router-dom'
import Navbar from '../components/Navbar'
import Assessment from '../pages/Assessment'
import Home from '../pages/Home'
import LessonDetail from '../pages/LessonDetail'
import Login from '../pages/Login'
import NotFound from '../pages/NotFound'
import Practice from '../pages/Practice'
import Progress from '../pages/Progress'
import Roadmap from '../pages/Roadmap'
import Signup from '../pages/Signup'

function AppRoutes() {
  return (
    <>
      <Navbar />
      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/assessment" element={<Assessment />} />
        <Route path="/roadmap" element={<Roadmap />} />
        <Route path="/lesson/:lessonId" element={<LessonDetail />} />
        <Route path="/practice/:lessonId" element={<Practice />} />
        <Route path="/progress" element={<Progress />} />
        <Route path="/signup" element={<Signup />} />
        <Route path="/login" element={<Login />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
    </>
  )
}

export default AppRoutes

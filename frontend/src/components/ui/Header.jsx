import React, {useState} from 'react'
import {Link} from 'react-router-dom'

const Header = () => {
  const [MenuIsOpen, setMenuIsOpen] = useState(false);

  return (
    <header className='mb-5'>
      {/* Desktop Navigation */}
      <div className=''>
        <span className='button text-green-900 bg-yellow-200'>
          <Link to={'/'}>MapYork</Link>
        </span>
        {/* <a href="/" className='justify-center'> Home </a> */}
        <span className=''>
          <a href="/blog" className='justify-center'> Blog </a>
          <a href="/parks" className='justify-center'> Parks </a>
          <a href="/libraries" className='justify-center'> Libraries </a>
        </span>
      </div>
      
      {/* Mobile-optimized Navigation */}
    </header>
  )
}

export default Header
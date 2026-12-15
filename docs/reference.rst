API reference
=============

.. py:module:: kjxqz

Searching
---------

.. function:: load(filename=DAWG_JS)

   Read a directed acyclic word graph (DAWG) from ``filename`` and return it
   as a dictionary. The default is the graph distributed with KJXQZ.
   Each call replaces the graph used by subsequent searches.

.. function:: search(letters, contains='')

   Return a list of matching words, longest first. Words of equal length
   are sorted alphabetically. Each word occurs only once.

   ``letters`` is a string of available tiles. Each can be used at most once.
   Use ``?`` for a blank. If you omit ``contains``, the search uses only
   the tiles you supply.

   ``contains`` is a pattern of consecutive squares on the board. Its
   letters don't use tiles from your rack. Each underscore uses one tile.
   A leading period anchors the pattern at the beginning of the word.
   A trailing period anchors it at the end. Both arguments ignore case.

>>> import kjxqz
>>> graph = kjxqz.load()
>>> kjxqz.search('E', '.at')
['ate', 'at']
>>> kjxqz.search('E', 'at.')
['eat', 'at']
>>> kjxqz.search('E', '.at_.')
['ate']

.. function:: isearch(letters, contains='')

   Yield matching words as they're found, without sorting them. Use
   ``isearch()`` when you want to stop as soon as you find a match.

>>> any(word == 'beat' for word in kjxqz.isearch('e?', 'at.'))
True

Both searches raise ``RuntimeError`` if you haven't loaded a graph.

Using your own words
--------------------

.. function:: load_words(words_filename=WORDS_TXT)

   Read a UTF-8 file with one word per line. Return the distinct words
   in sorted order. Use lowercase letters in your word list.

.. function:: build_dawg(words)

   Build and return a graph from an iterable of words. Building the graph
   doesn't load it for searching.

.. function:: make_dawg(filename=WEBSITE_DAWG_JS, words_filename=WORDS_TXT)

   Build a graph from a word list, write it to ``filename`` and return it.
   Pass the output file to :func:`load` or use ``--dawg`` on the command line.

For example, try the same rack against a list of just three words:

.. code-block:: console

   $ printf 'at\nate\ntea\n' > words.txt
   $ python -c "import kjxqz; kjxqz.make_dawg('tiny.js', 'words.txt')"
   $ kjxqz --dawg tiny.js search eat
   ate
   tea
   at

The packaged word list hasn't changed. Leave off ``--dawg`` to search it
again.

Building the website
--------------------

From a checkout of `kjxqz.com <https://github.com/grantjenks/kjxqz.com>`_,
run ``python -m kjxqz build`` to regenerate ``www/dawg.js``, ``kjxqz/dawg.js``,
and ``www/service-worker.js``. Running ``python -m kjxqz`` without arguments
also builds these files.
